from collections import deque

class Song:
    def __init__(self, info, requested_by):
        self.title = info.get("title")
        self.url = info.get("webpage_url") or info.get("url")
        self.thumbnail = info.get("thumbnail")
        self.duration = info.get("duration")
        self.views = info.get("view_count")
        self.channel_name = info.get("uploader") or info.get("channel")
        self.requested_by = requested_by
        self.audio_url = None

class QueueManager:
    def __init__(self):
        self.queues = {}

    def get_queue(self, chat_id):
        if chat_id not in self.queues:
            self.queues[chat_id] = deque()
        return self.queues[chat_id]

    def add(self, chat_id, song):
        self.get_queue(chat_id).append(song)

    def pop_next(self, chat_id):
        q = self.get_queue(chat_id)
        if q:
            return q.popleft()
        return None

    def clear(self, chat_id):
        if chat_id in self.queues:
            self.queues[chat_id].clear()

queue_manager = QueueManager()