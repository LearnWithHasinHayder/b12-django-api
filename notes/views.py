from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Note
from django.db.models import Q
# Create your views here.

def index(request):
    return render(request, 'notes/index.html')

# api/v1/notes - GET / POST
@csrf_exempt
@require_http_methods(["GET", "POST"])
def note_list(request):
    if request.method == "GET":
        notes = Note.objects.all()
        notes_data = [
            {
                "id": note.id,
                "title": note.title,
                "content": note.content,
                "created_at": note.created_at.isoformat(),
                "updated_at": note.updated_at.isoformat(),
            }
            for note in notes
        ]
        return JsonResponse({"notes": notes_data})
    elif request.method == "POST":
        try:
            data = json.loads(request.body)
            note = Note.objects.create(
                title=data.get("title",""),
                content=data.get("content", "")
            )
            return JsonResponse(
                {
                    "id": note.id,
                    "title": note.title,
                    "content": note.content,
                    "created_at": note.created_at.isoformat(),
                    "updated_at": note.updated_at.isoformat(),
                },
                status=201
            )
            
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)
        
        
# /api/v1/notes/<note_id> - GET, PUT, PATCH, DELETE

@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def note_detail(request, note_id):
    try:
        note = Note.objects.get(id=note_id)
    except Note.DoesNotExist:
        return JsonResponse({"error": "Note not found"}, status=404)
    
    if request.method == "GET":
        return JsonResponse(
            {
                "id": note.id,
                "title": note.title,
                "content": note.content,
                "created_at": note.created_at.isoformat(),
                "updated_at": note.updated_at.isoformat(),
            }
        )
    elif request.method == "PUT":
        try:
            data = json.loads(request.body)
            # if "title" in data:
            #     note.title = data.get("title")
            # if "content" in data:
            #     note.content = data.get("content")
            note.title = data.get("title",note.title)
            note.content = data.get("content", note.content)
            note.save()
            return JsonResponse(
                {
                    "id": note.id,
                    "title": note.title,
                    "content": note.content,
                    "created_at": note.created_at.isoformat(),
                    "updated_at": note.updated_at.isoformat(),
                }
            )
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)
        
    elif request.method == "DELETE":
        note.delete()
        return JsonResponse({"message": "Note deleted successfully"}, status=204)
    
    
@require_http_methods(["GET"])
def note_search(request):
    query = request.GET.get('q', '').strip()
    
    if not query:
        notes = Note.objects.all()
    else:
        notes = Note.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    
    notes_data = [
        {
            "id": note.id,
            "title": note.title,
            "content": note.content,
            "created_at": note.created_at.isoformat(),
            "updated_at": note.updated_at.isoformat(),
        }
        for note in notes
    ]
    return JsonResponse({"notes": notes_data})
