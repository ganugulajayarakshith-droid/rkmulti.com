"""M27 AI Chat — conversation_manager.

Purpose
-------
Manages multiple chat sessions (create/get/end).

Boundary
--------
* Session lifecycle.

Code → tests/modules/m27_ai_chat/test_conversation_manager.py · 🔒 locked (M27).
"""

from __future__ import annotations

from typing import Dict, Optional

from modules.m27_ai_chat.chat_session import ChatSession


class ConversationManager:
    def __init__(self) -> None:
        self._sessions: Dict[str, ChatSession] = {}

    def create_session(self, user_id: Optional[str] = None) -> ChatSession:
        session = ChatSession(user_id=user_id)
        self._sessions[session.session_id] = session
        return session

    def get_session(self, session_id: str) -> Optional[ChatSession]:
        return self._sessions.get(session_id)

    def end_session(self, session_id: str) -> bool:
        return self._sessions.pop(session_id, None) is not None

    def active_sessions(self) -> int:
        return len(self._sessions)
