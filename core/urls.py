from django.urls import path,include
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('tests',views.TestModelViewset)

urlpatterns = [
    path('hello/',views.HelloUser.as_view(),name="hello"),
    path('api/',include(router.urls)),
    path('api/login/',TokenObtainPairView.as_view(),name='token-obtain'),
    path('api/refresh/',TokenRefreshView.as_view(),name='token-refresh'),
    path('api/tests/<int:test_pk>/questions/',views.QuestionCreateApiView.as_view(),name = 'question-post'),
    path('api/tests/<int:test_pk>/submission/',views.SubmissionApiView.as_view(),name = 'submission-post'),
    path('api/submission/',views.SubmissionListView.as_view(),name = 'submission-list'),
]
