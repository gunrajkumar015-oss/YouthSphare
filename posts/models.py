from django.db import models
from django.contrib.auth.models import User
from hubs.models import Hub

# Create your models here.

class Post(models.Model):
    HUB_TYPES = (('PUBLIC', 'Public'), ('ANON', 'Anonymous'))
    
    hub = models.ForeignKey(Hub, on_delete=models.CASCADE, related_name='posts')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='posts')
    is_anonymous = models.BooleanField(default=False)
    
    title = models.CharField(max_length=200)
    content = models.TextField()
   
    likes = models.ManyToManyField(User, related_name='liked_posts', blank=True)
    dislikes = models.ManyToManyField(User, related_name='disliked_posts', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_likes(self):
            return self.likes.count()
    
    def total_dislikes(self):
        return self.dislikes.count()

    @property
    def score(self):
        return self.upvotes.count() - self.downvotes.count()

# 🖼️ Multiple Images Model
class PostImage(models.Model):
    post = models.ForeignKey(Post, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='post_images/')


# 💻 Multiple Code Snippets Model (With File Name/Title)
class PostCodeSnippet(models.Model):
    post = models.ForeignKey(Post, related_name='code_snippets', on_delete=models.CASCADE)
    title = models.CharField(max_length=100, default='snippet.txt')  # e.g., views.py, style.css
    language = models.CharField(max_length=50, default='python')      # e.g., python, javascript, html
    code = models.TextField()

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')    
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')   
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)   

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Comment by {self.author.username} on {self.post.title}"   