from __future__ import annotations

from typing import Any, Dict, Optional


class ConversationMemory:
	"""Lightweight chat memory stored in Django session.

	This keeps context between requests for the same browser session.
	"""

	SESSION_KEY = 'chat_memory'

	def __init__(self, session):
		self._session = session
		if self.SESSION_KEY not in self._session:
			self._session[self.SESSION_KEY] = {}

	@classmethod
	def from_request(cls, request) -> 'ConversationMemory':
		# Ensure a session exists
		if not getattr(request, 'session', None):
			raise ValueError('Request has no session')
		if not request.session.session_key:
			request.session.save()
		return cls(request.session)

	def _data(self) -> Dict[str, Any]:
		return self._session.get(self.SESSION_KEY, {})

	def get_last_book_title(self) -> Optional[str]:
		title = self._data().get('last_book_title')
		return title if isinstance(title, str) and title.strip() else None

	def set_last_book_title(self, title: str) -> None:
		data = self._data()
		data['last_book_title'] = (title or '').strip()
		self._session[self.SESSION_KEY] = data
		self._session.modified = True

	def set_last_book_meta(self, meta: Dict[str, Any]) -> None:
		data = self._data()
		# Keep only JSON-serializable basic fields
		safe_meta = {
			'title': meta.get('title'),
			'authors': meta.get('authors'),
			'price': meta.get('price'),
			'stock': meta.get('stock'),
		}
		data['last_book_meta'] = safe_meta
		self._session[self.SESSION_KEY] = data
		self._session.modified = True

	def get_last_book_meta(self) -> Dict[str, Any]:
		meta = self._data().get('last_book_meta')
		return meta if isinstance(meta, dict) else {}

	def clear(self) -> None:
		self._session[self.SESSION_KEY] = {}
		self._session.modified = True
