from alerts.models import Alert

def global_context(request):
    context = {}
    if request.user.is_authenticated:
        unresolved = Alert.objects.filter(is_resolved=False)
        if hasattr(request.user, 'facility') and request.user.facility and not request.user.is_admin:
            unresolved = unresolved.filter(facility=request.user.facility)
            context['unread_alerts_count'] = unresolved.count()
            context['recent_alerts'] = unresolved[:5]  # Show the 5 most recent unresolved alerts
    return context