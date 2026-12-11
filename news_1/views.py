from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
from rest_framework import status
from .permissions import *

# Create your views here.


@api_view(['GET', 'POST'])
def post_api_view_without_serializer(request):
    if request.method == 'GET':
        post = Post.objects.all()
        data = []
        for posts in post:
            data.append({'title': posts.title})
            
        return Response(data)

    elif request.method == 'POST':
        post = Post.objects.create(title=request.data['title'])
        return Response({'title': post.title}, status=status.HTTP_201_CREATED)   

        
@api_view(['GET', 'PUT', 'DELETE'])
def post_detail_api_view_without_serializer(request, pk):
    post = Post.objects.get(id=pk)
    if request.method == 'GET':
        return Response({'name': post.title,})

    if request.method == 'PUT':
        post.title = request.data['title']
        post.save()
        return Response({'message': 'POST uptated'})

    if request.method == 'DELETE':
        post.delete()
        return Response({'message': 'POST deleted'})
    
    
    
@api_view(['GET', 'POST'])
def post_list(request):
    if request.method == 'GET':
        post = Post.objects.all()
        serializers = PostSerializer(post)
        return Response(serializers.data)
    
    if request.method == 'POST':
        serializers = PostSerializer(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data)
    return Response(serializers.errors)
        


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def post_crud_api_views(request, pk):
    post = Post.objects.filter(id=pk).first()
    
    if post is None:
        return Response({"error": "POST does not exist"})
    
    if request.method == "GET":
        serializer = PostSerializer(post, many=True)
    if request.method == "PUT" or request.method == "PATCH":
        is_partial = request.method == "PATCH"
        serializer = PostSerializer(post, data = request.data, partial=is_partial)
        if serializer.is_valid():
            serializer.save()    
            return Response(serializer.data)
        return Response(serializer.errors)
    if request.method == "DELETE":
        post.delete()
        return Response({"message" : "post is deleted"})
    


@api_view(["POST", "GET"])
@custom_permission_required(["complete_task"])
def complete_task_api_view(request, pk):
    post = Post.objects.filter(id=pk).first()
    if request.method == "GET":
        return Response({"is_completed": post.is_completed})
    
    if post.is_completed:
        return Response({"error": "POST is completed already"})
    
    post.is_completed = True
    post.save()
    return Response({"message": "Post completed successfuly"}, status=status.HTTP_200_OK)



@api_view(["GET"])
@is_admin_user
def test_admin(request):
    if not request.user.is_authenticated:
        return Response({"error": "user is not authenticate"})
    
    if not request.user.is_staff:
        return Response({"error": "You are not admin"})
    return Response({"message": "Welcome Admin"})



@api_view(["GET", "POST"])
@has_permission_or_readonly(["news_1.complete_task"])
def test_permission(request):
    if request.method == "GET":
        return Response({"message": "you can just read"})
    
    if request.method == "POST":
        return Response({"message": "you can create"})

    return Response({"error": "eror"})




@api_view(["GET"])
@custom_role_required(["Manager"])
def test_role(request):
    if not request.user.is_authenticated:
        return Response({"error": "NOT authenticaded"})

    if request.user.groups.filter(name="Manager").exists():
        return Response({"message": "Welcome Manager"})
    return Response({"error": "You are not Manager"})