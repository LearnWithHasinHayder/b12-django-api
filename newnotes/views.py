from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from notes.models import Note
from .serializers import NoteSerializer
# Create your views here.

@api_view(['GET'])
def hello_world(request):
    return Response({"message": "Hello, world!"}, status=status.HTTP_200_OK)

class HelloWorldAPIView(APIView):
    def get(self, request):
        return Response({"message": "Hello, world from APIView!"}, status=status.HTTP_200_OK)
    
    def post(self, request):
        message = "This is a post request!"
        return Response({"message": message}, status=status.HTTP_201_CREATED)
    
    # def put(self, request):
    #     message = "This is a put request!"
    #     return Response({"message": message}, status=status.HTTP_200_OK)
    
    # def delete(self, request):
    #     message = "This is a delete request!"
    #     return Response({"message": message}, status=status.HTTP_200_OK)
    
    # def patch(self, request):
    #     message = "This is a patch request!"
    #     return Response({"message": message}, status=status.HTTP_200_OK)
    
    
@api_view(['GET','POST'])
def note_list(request):
    if request.method == 'GET':
        notes = Note.objects.all()
        serializer = NoteSerializer(notes, many=True)
        return Response({'notes':serializer.data})
    elif request.method=='POST':
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=400)
    

class NoteDetail(APIView):
    def get_object(self, note_id):
        try:
            return Note.objects.get(id=note_id)
        except Note.DoesNotExist:
            return None
        
    def get(self, request, note_id):
        # note = Note.objects.get(id=note_id)
        note = self.get_object(note_id)
        if note is None:
            return Response({'error': 'Note not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = NoteSerializer(note)
        return Response(serializer.data)
    
    def put(self, request, note_id):
        note = self.get_object(note_id)
        if note is None:
            return Response({'error': 'Note not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = NoteSerializer(note, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, note_id):
        note = self.get_object(note_id)
        if note is None:
            return Response({'error': 'Note not found'}, status=status.HTTP_404_NOT_FOUND)
        note.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    def patch(self, request, note_id):
        note = self.get_object(note_id)
        if note is None:
            return Response({'error': 'Note not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = NoteSerializer(note, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)