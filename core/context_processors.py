from .models import Profile


def site_profile(request):
    """Makes the profile available in every template as `site_profile`."""
    return {"site_profile": Profile.objects.first()}
