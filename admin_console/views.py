from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.utils import timezone
from random import sample

from tickets.models import Ticket, Draw


def _to_set(csv_nums: str) -> set[int]:
    """'1,2,3,4,5,6' → {1,2,3,4,5,6}"""
    return {int(x) for x in csv_nums.replace(" ", "").split(",") if x}


def _rank_for(ticket_nums: set[int], draw_nums: set[int], bonus: int) -> int:
    """티켓 번호와 당첨번호 비교해 등수 계산"""
    m = len(ticket_nums & draw_nums)
    bonus_hit = (bonus in ticket_nums)

    if m == 6: return 1
    if m == 5 and bonus_hit: return 2
    if m == 5: return 3
    if m == 4: return 4
    if m == 3: return 5
    return 0


@staff_member_required
def winners(request, round_no: int):
    draw = get_object_or_404(Draw, round_no=round_no)

    draw_nums = _to_set(draw.numbers)
    bonus = int(draw.bonus)

    rows = []
    qs = Ticket.objects.select_related("user").filter(round_no=round_no).order_by("created_at")
    for t in qs:
        tset = _to_set(t.numbers)
        rank = _rank_for(tset, draw_nums, bonus)
        if rank > 0:   # 당첨자만 표시
            rows.append({
                "rank": rank,
                "ticket": t,
                "match_count": len(tset & draw_nums),
                "has_bonus": (bonus in tset),
            })

    rows.sort(key=lambda r: (r["rank"], r["ticket"].created_at))

    return render(request, "admin_console/winners.html", {
        "draw": draw,
        "rows": rows,
    })


@staff_member_required
def overview(request):
    PRICE = 1000  # 티켓 가격

    by_round = (
        Ticket.objects.values("round_no")
        .annotate(count=Count("id"))
        .order_by("round_no")
    )

    stats = []
    for item in by_round:
        rn = item["round_no"]
        cnt = item["count"]
        stats.append({"round_no": rn, "count": cnt, "total": cnt * PRICE})

    return render(request, "admin_console/overview.html", {"stats": stats})


@staff_member_required
def draw(request):
    if request.method == "POST":
        round_no = int(request.POST.get("round_no"))
        mode = request.POST.get("mode", "manual")

        # 자동 모드
        if mode == "auto":
            nums = sorted(sample(range(1, 46), 6))

        # 수동 모드
        else:
            raw = request.POST.get("numbers", "")
            nums = sorted({int(x) for x in raw.replace(" ", "").split(",") if x})
            if len(nums) != 6:
                return render(request, "admin_console/draw.html", {
                    "error": "수동 번호는 쉼표로 구분된 6개여야 합니다."
                })

        # 보너스 번호
        bonus = int(request.POST.get("bonus", "0"))

        Draw.objects.update_or_create(
            round_no=round_no,
            defaults={
                "numbers": ",".join(map(str, nums)),
                "bonus": bonus,
                "draw_date": timezone.now().date(),
            },
        )

        return redirect("admin_console:overview")

    return render(request, "admin_console/draw.html")


@staff_member_required
def draw_auto(request, round_no: int):
    nums = sorted(sample(range(1, 46), 6))
    bonus = sample([n for n in range(1, 46) if n not in nums], 1)[0]

    Draw.objects.update_or_create(
        round_no=round_no,
        defaults={
            "numbers": ",".join(map(str, nums)),
            "bonus": bonus,
            "draw_date": timezone.now().date(),
        },
    )

    return redirect("admin_console:winners", round_no=round_no)
