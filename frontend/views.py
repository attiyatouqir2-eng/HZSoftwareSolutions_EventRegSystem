from django.shortcuts import render
from events.models import Event, Registration
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny

# ======== Pages ========
def signup_page(request):
    return render(request, "frontend/signup-page.html")

def login_page(request):
    return render(request, "frontend/login-page.html")

def index_page(request):
    return render(request, "frontend/index.html")

def all_events_page(request):
    """
    Display all events and mark events already registered by the user
    """
    events = Event.objects.all().order_by('date')
    user_registrations = []
    if request.user.is_authenticated:
        user_registrations = Registration.objects.filter(user=request.user).values_list('event_id', flat=True)

    return render(request, "frontend/all-events.html", {
        "events": events,
        "user_registrations": user_registrations
    })

def frontend_page(request, page):
    """
    Generic view to render any frontend page like 'events', 'profile', etc.
    """
    return render(request, f'frontend/{page}.html')


# ======== Signup API ========
class SignupAPI(APIView):
    permission_classes = [AllowAny]  # public

    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        if not username or not email or not password:
            return Response({"error": "All fields are required."}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists."}, status=status.HTTP_400_BAD_REQUEST)

        User.objects.create_user(username=username, email=email, password=password)
        return Response({"message": "Account created successfully!"}, status=status.HTTP_201_CREATED)


# ======== Login API ========
class LoginAPI(APIView):
    permission_classes = [AllowAny]  # public

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "Both fields are required."}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                "message": "Login successful!",
                "refresh": str(refresh),
                "access": str(refresh.access_token)
            })
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)