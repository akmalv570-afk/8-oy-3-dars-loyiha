from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Test(models.Model):
    title = models.TextField()
    creator = models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class Question(models.Model):
    title = models.TextField()
    test = models.ForeignKey(Test,on_delete = models.CASCADE,related_name='questions')
    created_at = models.DateTimeField(auto_now_add=True)

class Answer(models.Model):
    title = models.TextField()
    is_correct = models.BooleanField(default=False)
    question = models.ForeignKey(Question,on_delete=models.CASCADE,related_name="answers")
    created_at = models.DateTimeField(auto_now_add=True)


class Submissions(models.Model):
    test = models.ForeignKey(Test,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class SelectedAnswer(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE)
    answer = models.ForeignKey(Answer,on_delete=models.CASCADE)
    is_correct = models.BooleanField()
    submission = models.ForeignKey(Submissions,on_delete=models.CASCADE,related_name='selected_answers')
    created_at = models.DateTimeField(auto_now_add=True)