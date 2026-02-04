from django.shortcuts import render
from django.contrib.auth.models import User
from django.http import Http404

from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import authentication, permissions
from rest_framework.exceptions import PermissionDenied

from lead.serializers import UserSerializer, LeadSerializer
from lead.models import Lead


class UserSignUpView(CreateAPIView):

    serializer_class = UserSerializer


class LeadCreateList(CreateAPIView, ListAPIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = LeadSerializer

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)

    def get_queryset(self):
        return Lead.objects.filter(owner=self.request.user)


class LeadRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = LeadSerializer

    lookup_field = 'pk'

    def get_queryset(self):
        return Lead.objects.filter(owner=self.request.user)
