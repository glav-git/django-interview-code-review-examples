from django.db import models


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status='published')

    def get_popular_posts(self):
        posts = self.get_queryset()
        popular = []

        for post in posts:
            if post.views > 1000:
                post.comment_count = post.comments.count()
                popular.append(post)

        popular.sort(key=lambda x: x.views, reverse=True)
        return popular[:10]

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=20)
    views = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = models.Manager()
    published = PublishedManager()
