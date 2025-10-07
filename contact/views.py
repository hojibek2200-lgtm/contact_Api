from django.core.serializers import serialize
from django.shortcuts import render, get_object_or_404
from .serializer import ContactSerializer
from .models import Contact
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView,DestroyAPIView, \
    RetrieveUpdateDestroyAPIView
from rest_framework.views import APIView
from rest_framework.response import Response


class ContactListApiView(APIView):
    def get(self, request):
        try:
            contacts = Contact.objects.all()
            serializer = ContactSerializer(contacts, many=True)
            return Response(serializer.data)
        except:
            return Response({"status":"Something went wrong!"})


class ContactCreateAPIView(APIView):
    def post(self, request):
        malumotlar = request.data
        serializer = ContactSerializer(data=malumotlar)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status':'Contact created soccessfully',
                'they are':serializer.data
            }
            return Response(info)
        else:
            return Response({"status":"Someting went wrong!"})


class ContactUpdateAPIView(APIView):
    def put(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status": "serializer is not available"})
        except:
            return Response({"status":"Bunday Id li kontakt mavjud emas!"})


    def patch(self,request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status": "serializer is not available"})
        except:
            return Response({"status": "Bunday Id li kontakt mavjud emas!"})


class ContactDeleteAPIView(APIView):

    def delete(self, request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        contact.delete()
        return Response({"status":"Contact deleted successfully"})


class ContactRetrieveAPIView(APIView):
    def get(self, request, pk):
        contact =get_object_or_404(Contact, pk=pk)
        serializer = ContactSerializer(contact)
        return Response(serializer.data)


class ContactMixedAPIView(APIView):
        def put(self, request, pk):
            try:
                contact = Contact.objects.get(pk=pk)
                serializer = ContactSerializer(contact, data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                else:
                    return Response({"status": "serializer is not available"})
            except:
                return Response({"status": "Bunday Id li kontakt mavjud emas!"})

        def patch(self, request, pk):
            try:
                contact = Contact.objects.get(pk=pk)
                serializer = ContactSerializer(contact, data=request.data, partial=True)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                else:
                    return Response({"status": "serializer is not available"})
            except:
                return Response({"status": "Bunday Id li kontakt mavjud emas!"})

        def get(self, request, pk):
            contact = get_object_or_404(Contact, pk=pk)
            serializer = ContactSerializer(contact)
            return Response(serializer.data)

        def delete(self, request, pk):
            contact = get_object_or_404(Contact, pk=pk)
            contact.delete()
            return Response({"status": "Contact deleted successfully"})








