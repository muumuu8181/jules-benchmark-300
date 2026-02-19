import random
import threading
from enum import Enum
from typing import List, Dict, Optional

class State(Enum):
    FOLLOWER = "follower"
    CANDIDATE = "candidate"
    LEADER = "leader"

class RaftNode:
    def __init__(self, node_id: str, peers: List[str]):
        self.node_id = node_id
        self.peers = peers
        self.state = State.FOLLOWER
        self.current_term = 0
        self.voted_for: Optional[str] = None
        self.log: List[Dict] = []
        self.commit_index = 0
        self.last_applied = 0
        # リーダー用
        self.next_index: Dict[str, int] = {}
        self.match_index: Dict[str, int] = {}

    def start_election(self):
        # TODO: 選挙ロジックを実装
        pass

    def append_entries(self, term, leader_id, entries):
        # TODO: ログ複製を実装
        pass

    def request_vote(self, term, candidate_id, last_log_index, last_log_term):
        # TODO: 投票ロジックを実装
        pass
