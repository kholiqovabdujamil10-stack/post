from django.urls import path
from .views import *

urlpatterns = [
    path('post-api-view-without-serializer/', post_api_view_without_serializer),
    path('post-detail-api-view-without-serializer/<int:pk>/', post_detail_api_view_without_serializer),
    path('post-list/', post_list),
    path('post-crud-api-view/<int:pk>/', post_crud_api_views),
    path('complete-task-api-view/<int:pk>/', complete_task_api_view),

    path('test-admin/', test_admin),
    path('test-permission/', test_permission),
    path('test-role/', test_role),
]