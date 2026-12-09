from django.urls import path
from .views import *

urlpatterns = [
    path('post-api-view-without-serializer/', post_api_view_without_serializer),
    path('post-detail-api-view-without-serializer/', post_detail_api_view_without_serializer),
    path('post-list', post_list),
    path('post-crud-api-view', post_crud_api_views),
        
]
