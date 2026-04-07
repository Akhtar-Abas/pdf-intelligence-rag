import os
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.files.storage import default_storage
from .helper import ingest_pdf_to_pinecone, get_answer_from_pdf


@api_view(['POST'])
def upload_pdf(request):
    if 'file' not in request.FILES:
        return Response({"error": "please upload a file!"}, status=400)

    file_obj = request.FILES['file']
    
    # Temporary save karein taaki LangChain ise parh sake
    file_path = default_storage.save(f"temp/{file_obj.name}", file_obj)
    full_path = default_storage.path(file_path)

    try:
        # Utils wala function call karein jo Pinecone bhejega
        ingest_pdf_to_pinecone(full_path)
        return Response({"message": "File received and read successfully!"})
    except Exception as e:
        return Response({"error": str(e)}, status=500)
    finally:
        # Kaam khatam, file delete!
        if os.path.exists(full_path):
            os.remove(full_path)


@api_view(['POST'])
def ask_question(request):
    question = request.data.get('question')
    if not question:
        return Response({"error": "Please ask a question!"}, status=400)

    try:
        # Ye function Pinecone se relevant tukde nikal kar AI ko bhejega
        answer = get_answer_from_pdf(question)
        return Response({"answer": answer})
    except Exception as e:
        return Response({"error": str(e)}, status=500)