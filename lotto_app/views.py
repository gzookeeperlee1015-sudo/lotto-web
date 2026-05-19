from django.shortcuts import render

import random
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Draw, Ticket

class IndexView(generic.ListView):
    template_name = 'lotto_app/index.html'
    context_object_name = 'latest_draw_list'

    def get_queryset(self):
        # 역대 추첨 결과를 최신순으로 5개 반환
        return Draw.objects.filter(winning_numbers__isnull=False).order_by('-round_number')[:5]

class TicketCreateView(LoginRequiredMixin, generic.CreateView):
    model = Ticket
    fields = ['is_auto', 'numbers']
    template_name = 'lotto_app/ticket_form.html'
    success_url = reverse_lazy('lotto:my_tickets')

    def form_valid(self, form):
        form.instance.user = self.request.user
        
        # 현재 진행 중인 회차를 가져오거나 없으면 생성
        current_draw, created = Draw.objects.get_or_create(winning_numbers__isnull=True, defaults={'round_number': 1})
        if not created and not current_draw:
            last_draw = Draw.objects.order_by('-round_number').first()
            current_draw = Draw.objects.create(round_number=last_draw.round_number + 1)
            
        form.instance.draw = current_draw

        # 자동 모드일 경우 번호 생성
        if form.instance.is_auto:
            auto_numbers = sorted(random.sample(range(1, 46), 6))
            form.instance.numbers = ','.join(map(str, auto_numbers))

        return super().form_valid(form)

class TicketListView(LoginRequiredMixin, generic.ListView):
    template_name = 'lotto_app/ticket_list.html'
    context_object_name = 'my_tickets'

    def get_queryset(self):
        # 로그인한 사용자의 티켓만 최신순으로 필터링
        return Ticket.objects.filter(user=self.request.user).order_by('-created_at')