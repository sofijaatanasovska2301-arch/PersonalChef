from django.contrib.auth.decorators import login_required
from django.db.models import Q, Max
from django.shortcuts import render, redirect, get_object_or_404

from accounts.models import User
from .forms import MessageForm
from .models import Message


@login_required
def inbox(request):
    user = request.user
    messages_qs = Message.objects.filter(Q(sender=user) | Q(recipient=user))

    partner_ids = set()
    for m in messages_qs:
        partner_ids.add(m.sender_id if m.sender_id != user.id else m.recipient_id)

    conversations = []
    for pid in partner_ids:
        partner = User.objects.get(id=pid)
        last_message = messages_qs.filter(Q(sender_id=pid) | Q(recipient_id=pid)).order_by('-created_at').first()
        unread = messages_qs.filter(sender_id=pid, recipient=user, is_read=False).count()
        conversations.append({'partner': partner, 'last_message': last_message, 'unread': unread})

    conversations.sort(key=lambda c: c['last_message'].created_at, reverse=True)

    return render(request, 'messaging/inbox.html', {'conversations': conversations})


@login_required
def conversation(request, user_id):
    partner = get_object_or_404(User, id=user_id)
    user = request.user

    thread = Message.objects.filter(
        Q(sender=user, recipient=partner) | Q(sender=partner, recipient=user)
    ).order_by('created_at')

    thread.filter(sender=partner, recipient=user, is_read=False).update(is_read=True)

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = user
            msg.recipient = partner
            msg.save()
            return redirect('messaging:conversation', user_id=partner.id)
    else:
        form = MessageForm()

    return render(request, 'messaging/conversation.html', {
        'partner': partner,
        'thread': thread,
        'form': form,
    })


@login_required
def start_conversation(request, user_id):
    return redirect('messaging:conversation', user_id=user_id)
