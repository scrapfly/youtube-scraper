"""Inspect the example without importing the live scraper."""

import ast
import inspect
import json
from pathlib import Path


class Example:
    ROOT = Path(__file__).parent
    MODULE = "youtube"

    @staticmethod
    def bind(args: ast.arguments, call: ast.Call) -> None:
        param = inspect.Parameter
        params = []
        positional = args.posonlyargs + args.args
        for index, arg in enumerate(positional):
            kind = param.POSITIONAL_ONLY if index < len(args.posonlyargs) else param.POSITIONAL_OR_KEYWORD
            default = param.empty if index < len(positional) - len(args.defaults) else None
            params.append(param(arg.arg, kind, default=default))
        if args.vararg:
            params.append(param(args.vararg.arg, param.VAR_POSITIONAL))
        for arg, value in zip(args.kwonlyargs, args.kw_defaults):
            params.append(param(arg.arg, param.KEYWORD_ONLY, default=param.empty if value is None else None))
        if args.kwarg:
            params.append(param(args.kwarg.arg, param.VAR_KEYWORD))
        if any(isinstance(arg, ast.Starred) for arg in call.args):
            raise TypeError("Inspect positional expansion before updating the example")
        if not args.kwarg and any(kw.arg is None for kw in call.keywords):
            raise TypeError("Inspect keyword expansion before updating the example")
        inspect.Signature(params).bind(*call.args, **{kw.arg: kw.value for kw in call.keywords if kw.arg})

    @staticmethod
    def signature(function: ast.FunctionDef | ast.AsyncFunctionDef) -> dict:
        args = function.args
        return {
            "async": isinstance(function, ast.AsyncFunctionDef),
            "parameters": [arg.arg for arg in args.posonlyargs + args.args + args.kwonlyargs],
        }

    @classmethod
    def describe(cls) -> dict:
        module = ast.parse((cls.ROOT / (cls.MODULE + ".py")).read_text(encoding="utf-8"))
        runner = ast.parse((cls.ROOT / "run.py").read_text(encoding="utf-8"))
        functions = {
            node.name: node for node in module.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        calls = {}
        for node in ast.walk(runner):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                continue
            if not isinstance(node.func.value, ast.Name) or node.func.value.id != cls.MODULE:
                continue
            function = functions[node.func.attr]
            cls.bind(function.args, node)
            calls[function.name] = cls.signature(function)
        return calls


if __name__ == "__main__":
    print(json.dumps(Example.describe(), indent=2, sort_keys=True))
