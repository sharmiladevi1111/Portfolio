from django.db import models


class Profile(models.Model):
    """Singleton-style model holding the owner's headline info."""
    full_name = models.CharField(max_length=120)
    title = models.CharField(max_length=160)
    tagline = models.CharField(max_length=220, blank=True)
    bio = models.TextField()
    short_bio = models.TextField(blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    resume_file = models.FileField(upload_to="resume/", blank=True, null=True)
    profile_photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    years_experience_note = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return self.full_name


class SkillCategory(models.Model):
    name = models.CharField(max_length=80)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "Skill categories"

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=60)
    proficiency = models.PositiveIntegerField(default=70, help_text="0-100")
    icon_class = models.CharField(max_length=60, blank=True, help_text="Bootstrap icon class, e.g. bi-filetype-py")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    tagline = models.CharField(max_length=220)
    description = models.TextField()
    tech_stack = models.CharField(max_length=250, help_text="Comma separated, e.g. Django, Bootstrap, SQLite")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    cover_emoji = models.CharField(max_length=8, default="🧩", help_text="Fallback visual when no image is set")
    cover_image = models.ImageField(upload_to="projects/", blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]

    def __str__(self):
        return self.title


class Experience(models.Model):
    role = models.CharField(max_length=120)
    company = models.CharField(max_length=120)
    start_date = models.CharField(max_length=40)
    end_date = models.CharField(max_length=40)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.role} @ {self.company}"


class Education(models.Model):
    degree = models.CharField(max_length=160)
    institution = models.CharField(max_length=160)
    year = models.CharField(max_length=20)
    percentage = models.CharField(max_length=20, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.created_at:%Y-%m-%d})"
