from django.urls import path
from .views import SignupAPI, LoginAPI, EventListCreateAPI, RegistrationListCreateAPI, MyRegistrationsAPI, RegistrationDetailAPI, my_registrations_page
from .views import all_events_page
from .views import profile_page 
from .views import logout_view,  CurrentUserAPI
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("signup/", SignupAPI.as_view()),
    path("login/", LoginAPI.as_view()),
    path("events/", EventListCreateAPI.as_view()),
    path("registrations/", RegistrationListCreateAPI.as_view()),
    path("my-registrations/", MyRegistrationsAPI.as_view()),
    path("registrations/<int:pk>/", RegistrationDetailAPI.as_view()), 
    path("all-events-page/", all_events_page, name="all_events_page"),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path("my-registrations-page/", my_registrations_page, name="my_registrations_page"),
     path("profile-page/", profile_page, name="profile_page"),
     path("logout/", logout_view, name="logout"),
     path("api/current-user/", CurrentUserAPI.as_view(), name="current_user_api"),

]