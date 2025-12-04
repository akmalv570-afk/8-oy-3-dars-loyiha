from rest_framework import serializers
from django.contrib.auth import get_user_model
from . models import Test,Question,Answer,SelectedAnswer,Submissions

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','first_name','last_name','username']



class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id','title',"is_correct"]

class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many = True)
    test = serializers.PrimaryKeyRelatedField(queryset = Test.objects.all(),write_only = True)
    
    class Meta:
        model = Question
        fields = ['id','title',"answers",'test']

    def create(self,validated_data):
        answers = validated_data.pop('answers')
        question = Question.objects.create(**validated_data)

        for answer in answers:
            Answer.objects.create(question = question,**answer)
        return question
    
    def validate_answers(self, answers):
        count = 0
        for answer in answers:
            if answer['is_correct']:
                count+=1
        if count !=1:
            raise serializers.ValidationError("Faqat bitta javobda togri variant bolishi kerak!")
        return answers
       
class TestSerializer(serializers.ModelSerializer):
    creator = serializers.PrimaryKeyRelatedField(read_only = True)
    questions = QuestionSerializer(many = True,read_only = True)
    
    class Meta:
        model  = Test
        fields = ['id','title','creator','questions']


class SelectedAnswerSerializer(serializers.Serializer):
    question = serializers.PrimaryKeyRelatedField(queryset = Question.objects.all())
    answer = serializers.PrimaryKeyRelatedField(queryset = Answer.objects.all())



class SubmissionSerializer(serializers.Serializer):
    selected_answers = SelectedAnswerSerializer(many = True)
    correct_count = serializers.IntegerField(read_only = True)
    created_at = serializers.DateTimeField(read_only = True )
    test = serializers.PrimaryKeyRelatedField(queryset = Test.objects.all())

    def create(self, validated_data):
            test = validated_data.pop("test")
            user = validated_data.pop('user')

            submission = Submissions.objects.create(user = user,test = test)
            
            count = 0
            
            for selected_answer in validated_data['selected_answers']:
                answer = selected_answer['answer']
                SelectedAnswer.objects.create(**selected_answer,submission = submission,is_correct = answer.is_correct)

                if answer.is_correct:
                    count+=1
            submission.correct_count = count

            return submission




