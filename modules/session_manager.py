import os
import json
import uuid

from config import SESSION_DIR


class SessionManager:

    def __init__(self):

        pass

    # ----------------------------------------
    # Create a new call session
    # ----------------------------------------

    def create_session(self):

        session_id = uuid.uuid4().hex

        session_path = os.path.join(
            SESSION_DIR,
            session_id
        )

        customer_path = os.path.join(
            session_path,
            "customer"
        )

        ai_path = os.path.join(
            session_path,
            "ai"
        )

        os.makedirs(customer_path, exist_ok=True)
        os.makedirs(ai_path, exist_ok=True)

        conversation_file = os.path.join(
            session_path,
            "conversation.json"
        )

        with open(conversation_file, "w") as f:

            json.dump(
                {
                    "session_id": session_id,
                    "messages": []
                },
                f,
                indent=4
            )

        return session_id

    # ----------------------------------------
    # Session Folder
    # ----------------------------------------

    def get_session_path(self, session_id):

        return os.path.join(
            SESSION_DIR,
            session_id
        )

    # ----------------------------------------
    # Customer Folder
    # ----------------------------------------

    def get_customer_folder(self, session_id):

        return os.path.join(
            self.get_session_path(session_id),
            "customer"
        )

    # ----------------------------------------
    # AI Folder
    # ----------------------------------------

    def get_ai_folder(self, session_id):

        return os.path.join(
            self.get_session_path(session_id),
            "ai"
        )

    # ----------------------------------------
    # Conversation JSON
    # ----------------------------------------

    def get_conversation_file(self, session_id):

        return os.path.join(
            self.get_session_path(session_id),
            "conversation.json"
        )

    # ----------------------------------------
    # Save Conversation
    # ----------------------------------------

    def save_message(
            self,
            session_id,
            role,
            message
    ):

        conversation = self.load_conversation(
            session_id
        )

        conversation["messages"].append(
            {
                "role": role,
                "content": message
            }
        )

        with open(
                self.get_conversation_file(session_id),
                "w"
        ) as f:

            json.dump(
                conversation,
                f,
                indent=4
            )

    # ----------------------------------------
    # Load Conversation
    # ----------------------------------------

    def load_conversation(
            self,
            session_id
    ):
        print("session_id = ",session_id)

        with open(
                self.get_conversation_file(session_id),
                "r"
        ) as f:

            return json.load(f)