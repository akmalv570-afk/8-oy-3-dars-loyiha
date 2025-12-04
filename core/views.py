from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.viewsets import ModelViewSet
from . import serializers 
from . import models
from rest_framework.permissions import IsAuthenticated



class HelloUser(APIView):
    def get(self,request:Request):
        return Response({"message":'Hello user'})
    

class TestModelViewset(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = serializers.TestSerializer
    queryset = models.Test.objects.all()

    def get_queryset(self):
        return models.Test.objects.filter(creator=self.request.user)

    def perform_create(self, serializer):
        serializer.save(creator = self.request.user)


class QuestionCreateApiView(APIView):
    def post(self,request:Request,test_pk):
        try:
            test = models.Test.objects.get(pk = test_pk)
        except models.Test.DoesNotExist:
            return Response({"error":"Test not found"})

        question_serializer = serializers.QuestionSerializer(data = request.data)
        question_serializer.is_valid(raise_exception=True)
        question_serializer.save(test = test)

        return Response(question_serializer.data,status=status.HTTP_201_CREATED)


class SubmissionApiView(APIView):
    permission_classes = [IsAuthenticated]

    def post(sefl,request,test_pk):
        try:
            test = models.Test.objects.get(pk=test_pk)
        except models.Test.DoesNotExist:
            return Response({"error":"Test not found"})

        serializer = serializers.SubmissionSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(test = test, user = sefl.request.user)

        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
class SubmissionListView(ListAPIView):
    serializer_class = serializers.SubmissionSerializer
    queryset = models.Submissions.objects.all()