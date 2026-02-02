from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.shortcuts import get_object_or_404, render

from .models import Event, Registration
from .serializers import (
    UserSerializer,
    EventSerializer,
    RegistrationCreateSerializer,
    RegistrationListSerializer,
)
from rest_framework.permissions import IsAuthenticated

# ---------------- FRONTEND PAGES ----------------
def index(request):
    return render(request, "events/index.html")

def all_events_page(request):
    return render(request, "events/all-events.html")

def my_registrations_page(request):
    return render(request, "events/my-registrations.html")

def index(request):
    return render(request, 'index.html', {
        'show_admin': request.user.is_staff
    })
# ---------------- AUTH ----------------
class SignupAPI(APIView):
    permission_classes = []

    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "Username and password required"}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"}, status=400)

        User.objects.create_user(username=username, email=email, password=password)
        return Response({"message": "Signup successful"}, status=201)


class LoginAPI(APIView):
    permission_classes = []

    def post(self, request):
        user = authenticate(
            username=request.data.get("username"),
            password=request.data.get("password"),
        )

        if not user:
            return Response({"error": "Invalid credentials"}, status=401)

        refresh = RefreshToken.for_user(user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })


# ---------------- EVENTS ----------------
class EventListCreateAPI(generics.ListAPIView):
    """
    List all upcoming events for the home page.
    """
    queryset = Event.objects.all().order_by("date")
    serializer_class = EventSerializer
    permission_classes = []


# ---------------- REGISTRATION ----------------
class RegistrationListCreateAPI(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == "POST":
            return RegistrationCreateSerializer
        return RegistrationListSerializer

    def get_queryset(self):
        # Only registrations of the current user
        return Registration.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ---------------- MY REGISTRATIONS ----------------
class MyRegistrationsAPI(generics.ListAPIView):
    """
    List all events the logged-in user has registered for.
    """
    serializer_class = RegistrationListSerializer  # Use the correct serializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)


# ---------------- DELETE REGISTRATION ----------------
class RegistrationDetailAPI(generics.DestroyAPIView):
    serializer_class = RegistrationListSerializer  # Use the correct serializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        reg_id = self.kwargs["pk"]
        return get_object_or_404(Registration, id=reg_id, user=self.request.user)
    
# ---------------- PROFILE PAGE ----------------

from django.contrib.auth import logout
from django.shortcuts import redirect

def profile_page(request):
    return render(request, "events/profile.html")

def logout_view(request):
    logout(request)
    return redirect("/login-page/") 

class CurrentUserAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)