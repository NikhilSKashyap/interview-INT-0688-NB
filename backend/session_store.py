import uuid
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class SessionData:
    session_id: str
    customer_id: str
    customer_name: str
    conversation: list = field(default_factory=list)
    cart: dict = field(default_factory=dict)  # {product_id: qty}
    created_at: datetime = field(default_factory=datetime.utcnow)
    last_active: datetime = field(default_factory=datetime.utcnow)

_sessions: dict[str, SessionData] = {}

def create_session(customer_id: str = "cust_001", customer_name: str = "Sarah Johnson") -> SessionData:
    session_id = str(uuid.uuid4())
    session = SessionData(
        session_id=session_id,
        customer_id=customer_id,
        customer_name=customer_name,
    )
    _sessions[session_id] = session
    return session

def get_session(session_id: str) -> SessionData | None:
    return _sessions.get(session_id)

def save_session(session: SessionData) -> None:
    session.last_active = datetime.utcnow()
    _sessions[session.session_id] = session

def delete_session(session_id: str) -> bool:
    if session_id in _sessions:
        del _sessions[session_id]
        return True
    return False
