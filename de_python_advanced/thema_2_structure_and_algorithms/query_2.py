from dataclasses import dataclass


class SubscriptionManager:
    def __init__(self, db: dict = {}):
        self.db = db

    def subscribe(self, user: str, category: str):
        if user not in self.db:
            self.db[user] = {"category": {category}}
        else:
            self.db[user]['category'].add(category)

    def unsubscribe(self, user_id: str, category: str):
        if not user_id in self.db:
            raise KeyError('User not found')
        elif category not in self.db[user_id]['category']:
            raise KeyError('Category not found')
        else:
            self.db[user_id]['category'].remove(category)

    def get_user_subscriptions(self, user_id: str) -> set:
        return self.db[user_id]['category']

    def get_category_subscribers(self, category: str) -> set:
        return {x for x, y in self.db.items() if category in y['category']}

    def is_subscribed(self, user_id: str, category: str) -> bool:
        return category in self.db[user_id]['category']

    def get_db(self):
        return self.db


manager = SubscriptionManager()

manager.subscribe("user1", "sports")
manager.subscribe("user1", "music")
manager.subscribe("user2", "sports")

manager = SubscriptionManager()

manager.subscribe("user1", "sports")
manager.subscribe("user1", "music")
manager.subscribe("user2", "sports")

print(manager.get_user_subscriptions("user1"))  # {"sports", "music"}
print(manager.get_category_subscribers("sports"))  # {"user1", "user2"}
print(manager.is_subscribed("user2", "music"))  # False

manager.unsubscribe("user1", "music")
print(manager.get_user_subscriptions("user1"))  # {"sports"}
print(manager.get_db())
