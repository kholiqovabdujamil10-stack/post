from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
from rest_framework import status
 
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
        serializer = PostSerializer(post)
        return Response(serializer.data)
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