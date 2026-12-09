from django.db import models
from django.contrib.auth.models import User

class Poll(models.Model):
    CATEGORY_CHOICES = (
        ('tech', '💻 Tech & AI'),
        ('exams', '📚 Exams (SSC, GATE, College)'),
        ('sports', '🏏 Cricket & Sports'),
        ('memes', '🔥 Memes & College Life'),
    )

    question = models.CharField(max_length=255)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='tech')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_votes(self):
        return self.votes.count()

    def user_voted_option(self, user):
        """Returns the option ID voted by the specific user if exists."""
        vote = self.votes.filter(user=user).first()
        return vote.option.id if vote else None

    def __str__(self):
        return f"[{self.get_category_display()}] {self.question}"


class PollOption(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField(max_length=150)

    def vote_count(self):
        return self.votes.count()

    def vote_percentage(self):
        total = self.poll.total_votes()
        if total == 0:
            return 0
        return round((self.vote_count() / total) * 100, 1)

    def __str__(self):
        return f"{self.poll.question} -> {self.option_text}"


class Vote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='poll_votes')
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='votes')
    option = models.ForeignKey(PollOption, on_delete=models.CASCADE, related_name='votes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'poll') # Prevents duplicate voting

    def __str__(self):
        return f"{self.user.username} voted on '{self.poll.question}'"