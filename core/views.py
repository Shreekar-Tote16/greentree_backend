from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Applicant
from .serializers import ApplicantSerializer

class ApplicantViewSet(viewsets.ModelViewSet):
    queryset = Applicant.objects.all().order_by('-created_at')
    serializer_class = ApplicantSerializer

    @action(detail=False, methods=['get'])
    def stats(self, request):
        total = Applicant.objects.count()
        emailed = Applicant.objects.filter(emailed_jenny=True).count()
        shared = Applicant.objects.filter(shared_in_team_chat=True).count()
        return Response({
            "total": total,
            "emailed_jenny": emailed,
            "shared_in_team_chat": shared
        })
