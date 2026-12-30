from collections import defaultdict
from heapq import heappush, heappop, heapify

class Tweet:
    totalTweets = 0

    def __init__(self, userId: str, tweetId: int):
        self.userId = userId
        self.tweetId = tweetId
        self.order = Tweet.totalTweets+1
        Tweet.totalTweets += 1
    
    # Implemented this as __gt__ (opposite) to create a max heap
    def __lt__(self, other):
        return self.order > other.order

class Twitter:

    def __init__(self):
        self.__follow_map = defaultdict(set)
        self.__user_post_map = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        tweet = Tweet(userId, tweetId)
        self.__user_post_map[userId].append(tweet)

    def getNewsFeed(self, userId: int) -> List[int]:
        user_feed = self.__user_post_map[userId].copy()
        heapify(user_feed)

        for users in self.__follow_map[userId]:
            for tweet in self.__user_post_map[users]:
                heappush(user_feed, tweet)
        
        selected_feed = []
        while(user_feed):
            selected_feed.append(heappop(user_feed).tweetId)
            if len(selected_feed) >= 10: return selected_feed
        
        return selected_feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.__follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.__follow_map[followerId].discard(followeeId)
