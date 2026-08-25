"""FastAPI API composition layer."""
from __future__ import annotations

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse, RedirectResponse, Response

from .executor import execute
from .models import CommandRequest, Unsupported
from .parser import CommandParser, ParserError, get_parser
from .registry import RULES
from .validator import CommandValidationError, validate_action

app = FastAPI(title="Things Alive Smart Facility API", version="1.0.0")


def parser_dependency() -> CommandParser:
    return get_parser()


@app.get("/", include_in_schema=False)
def root() -> RedirectResponse:
    """Give browser visitors a useful entry point instead of a 404."""
    return RedirectResponse(url="/docs")


@app.get("/favicon.ico", include_in_schema=False)
def favicon() -> Response:
    return Response(status_code=204)


@app.exception_handler(CommandValidationError)
async def command_validation_handler(_: Request, exc: CommandValidationError) -> JSONResponse:
    return JSONResponse(status_code=exc.status_code, content={"success": False, "error": {"code": exc.code, "message": exc.message}})


@app.post("/command")
def command(request: CommandRequest, parser: CommandParser = Depends(parser_dependency)) -> dict:
    try:
        raw_action = parser.parse(request.text)
        action = validate_action(raw_action)
    except ParserError as exc:
        raise HTTPException(status_code=502, detail={"code": "PARSER_FAILURE", "message": str(exc)}) from exc

    action_data = action.model_dump(mode="json")
    if isinstance(action, Unsupported):
        return {"success": False, "action": action_data, "result": {"message": action.reason}}
    return {"success": True, "action": action_data, "result": execute(action)}


@app.get("/rules")
def get_rules(device_id: str | None = None) -> dict:
    rules = [rule for rule in RULES if device_id is None or rule["device_id"] == device_id]
    return {"success": True, "rules": rules, "count": len(rules)}
