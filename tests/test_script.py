"""
Test the Python side of enable_python_scripting, without starting a JVM.
"""

from types import SimpleNamespace
from unittest import mock

from scyjava import _script


def test_print_when_script_context_has_no_writer(capsys):
    objects = []
    object_service = SimpleNamespace(addObject=lambda obj, name: objects.append(obj))
    context = SimpleNamespace(service=lambda cls: object_service)
    script_context = SimpleNamespace(
        getWriter=lambda: None, getErrorWriter=lambda: None
    )
    arg = SimpleNamespace(
        vars={}, scriptContext=script_context, script='print("hello world")'
    )

    with (
        mock.patch.object(_script, "jimport"),
        mock.patch.object(_script, "to_java", lambda value: value),
        mock.patch.object(_script, "JImplements", lambda name: lambda cls: cls),
        mock.patch.object(_script, "JOverride", lambda method: method),
    ):
        _script.enable_python_scripting(context)
        objects[0].apply(arg)

    captured = capsys.readouterr()
    assert captured.out == "hello world\n", captured.err
