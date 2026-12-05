from typing import Final

BASE_FIELDS: Final[dict[str, object]] = {
    "session_id": "session-1",
    "transcript_path": "/home/dev/.claude/transcript.jsonl",
    "cwd": "/workspace",
    "prompt_id": "prompt-1",
    "scratchpad_dir": "/home/dev/scratchpad",
}

PRE_TOOL_USE_FIELDS: Final[dict[str, object]] = {
    **BASE_FIELDS,
    "hook_event_name": "PreToolUse",
    "permission_mode": "default",
    "tool_use_id": "toolu-1",
    "effort": {"level": "high"},
}

EDIT_PAYLOAD: Final[dict[str, object]] = {
    **PRE_TOOL_USE_FIELDS,
    "tool_name": "Edit",
    "tool_input": {
        "file_path": "/workspace/a.py",
        "old_string": "x = 1",
        "new_string": "x = 2",
        "replace_all": False,
    },
}

WRITE_PAYLOAD: Final[dict[str, object]] = {
    **PRE_TOOL_USE_FIELDS,
    "tool_name": "Write",
    "tool_input": {"file_path": "/workspace/b.py", "content": "print(1)"},
}

MULTI_EDIT_PAYLOAD: Final[dict[str, object]] = {
    **PRE_TOOL_USE_FIELDS,
    "tool_name": "MultiEdit",
    "tool_input": {
        "file_path": "/workspace/c.py",
        "edits": [
            {"old_string": "a", "new_string": "b", "replace_all": True},
            {"old_string": "c", "new_string": "d", "replace_all": False},
        ],
    },
}

NOTEBOOK_EDIT_PAYLOAD: Final[dict[str, object]] = {
    **PRE_TOOL_USE_FIELDS,
    "tool_name": "NotebookEdit",
    "tool_input": {
        "notebook_path": "/workspace/n.ipynb",
        "new_source": "print('hi')",
        "cell_id": "cell-1",
        "cell_type": "code",
        "edit_mode": "replace",
    },
}

ASK_USER_QUESTION_PAYLOAD: Final[dict[str, object]] = {
    **PRE_TOOL_USE_FIELDS,
    "tool_name": "AskUserQuestion",
    "tool_input": {
        "questions": [
            {
                "question": "Which library?",
                "header": "Library",
                "multiSelect": False,
                "options": [
                    {"label": "pydantic", "description": "Validation"},
                    {"label": "attrs", "description": None},
                ],
            }
        ],
    },
}

EXIT_PLAN_MODE_PAYLOAD: Final[dict[str, object]] = {
    **BASE_FIELDS,
    "hook_event_name": "PostToolUse",
    "permission_mode": "plan",
    "tool_name": "ExitPlanMode",
    "tool_use_id": "toolu-2",
    "effort": {"level": "medium"},
    "tool_response": {
        "plan": "1. do it",
        "isAgent": False,
        "filePath": "/home/dev/.claude/plans/plan.md",
    },
    "duration_ms": 42,
    "tool_input": {},
}

NOTIFICATION_PAYLOAD: Final[dict[str, object]] = {
    **BASE_FIELDS,
    "hook_event_name": "Notification",
    "message": "Claude needs your permission",
    "notification_type": "permission_prompt",
}

PROMPT_PAYLOAD: Final[dict[str, object]] = {
    **BASE_FIELDS,
    "hook_event_name": "UserPromptSubmit",
    "permission_mode": "default",
    "prompt": "add tests",
    "session_title": None,
}

STOP_PAYLOAD: Final[dict[str, object]] = {
    **BASE_FIELDS,
    "hook_event_name": "Stop",
    "permission_mode": "default",
    "stop_hook_active": False,
    "last_assistant_message": "Done.",
    "background_tasks": [
        {
            "id": "task-1",
            "status": "running",
            "description": "build",
            "type": "shell",
            "command": "make",
        }
    ],
    "session_crons": [],
    "effort": {"level": "low"},
}
