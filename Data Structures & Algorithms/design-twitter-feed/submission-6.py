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
    
    # Each user has their own tweets, already stored in chronological order.
    # You only need to initially insert the newest tweet from each user into the heap.
    # When you pop a tweet, insert the previous tweet from that same user.
    # This way, you never need to put all tweets into the heap.
    def getNewsFeed(self, userId: int) -> List[int]:
        max_heap = []

        # Add latest tweet from each relevant user
        users = self.__follow_map[userId] | {userId}

        for uid in users:
            posts = self.__user_post_map[uid]

            if posts:
                idx = len(posts) - 1
                tweet = posts[idx]

                max_heap.append((tweet, uid, idx))

        heapify(max_heap)

        selected_feed = []

        while max_heap and len(selected_feed) < 10:
            tweet, uid, idx = heappop(max_heap)
            selected_feed.append(tweet.tweetId)

            # Add previous tweet from the same user
            if idx > 0:
                idx -= 1
                previous_tweet = self.__user_post_map[uid][idx]

                heappush(max_heap, (previous_tweet, uid, idx))

        return selected_feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.__follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.__follow_map[followerId].discard(followeeId)
