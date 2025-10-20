from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponse
from .models import State, District, CourtComplex, Court, CauseListEntry
from django.core.paginator import Paginator
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from io import BytesIO
from captcha.helpers import captcha_image_url
from captcha.models import CaptchaStore
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from io import BytesIO
from .models import Case

# Index page with form and captcha
def index(request):
    states = State.objects.all()
    # create captcha
    new_key = CaptchaStore.generate_key()
    captcha_image = captcha_image_url(new_key)
    context = {'states': states, 'captcha_key': new_key, 'captcha_image': captcha_image}
    return render(request, 'app/index.html', context)


# AJAX endpoints for dependent selects
def districts_api(request, state_id):
    districts = District.objects.filter(state_id=state_id).values('id', 'name')
    return JsonResponse(list(districts), safe=False)


def complexes_api(request, district_id):
    complexes = CourtComplex.objects.filter(district_id=district_id).values('id', 'name')
    return JsonResponse(list(complexes), safe=False)


def courts_api(request, complex_id):
    courts = Court.objects.filter(complex_id=complex_id).values('id', 'name')
    return JsonResponse(list(courts), safe=False)


# Results view
def results_view(request):
# fetch params
    court_id = request.GET.get('court')
    date = request.GET.get('date')
    captcha_response = request.GET.get('captcha_1') # Captcha field name depends
    captcha_hash = request.GET.get('captcha_0')


    # verify captcha
    from captcha.models import CaptchaStore
    valid_captcha = False
    try:
        cs = CaptchaStore.objects.get(hashkey=captcha_hash)
        if cs.response == (captcha_response or '').strip().lower():
            valid_captcha = True
    except CaptchaStore.DoesNotExist:
        valid_captcha = False


    if not valid_captcha:
        return render(request, 'app/result_list.html', {'error': 'Invalid captcha'})


    qs = CauseListEntry.objects.all()
    if court_id:
        qs = qs.filter(court_id=court_id)
    if date:
        qs = qs.filter(date=date)


    paginator = Paginator(qs, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)


    context = {'page_obj': page_obj, 'query_params': request.GET}
    return render(request, 'app/result_list.html', context)


# ------------------------------
# Case List View
# ------------------------------
def case_list(request):
    # Get filter from query params (civil/criminal)
    case_type = request.GET.get('type', 'all')

    # Filter based on case type
    if case_type == 'civil':
        cases = Case.objects.filter(case_type='Civil')
    elif case_type == 'criminal':
        cases = Case.objects.filter(case_type='Criminal')
    else:
        cases = Case.objects.all()

    context = {
        'cases': cases,
        'selected_type': case_type,
    }
    return render(request, 'case_list.html', context)

# ------------------------------
# Download Filtered Cases as PDF
# ------------------------------
def download_pdf(request):
    case_type = request.GET.get('type', 'all')

    if case_type == 'civil':
        cases = Case.objects.filter(case_type='Civil')
    elif case_type == 'criminal':
        cases = Case.objects.filter(case_type='Criminal')
    else:
        cases = Case.objects.all()

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 770, "Court Cause List")

    p.setFont("Helvetica", 12)
    y = 740
    for case in cases:
        text = f"{case.cnr_number} ({case.case_type})"
        p.drawString(50, y, text)
        y -= 20
        if y < 50:
            p.showPage()
            y = 750

    p.save()
    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Case

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Case

def home(request):
    return render(request, 'home.html')

def civil_cases(request):
    cases = Case.objects.filter(case_category='Civil')
    return render(request, 'case_list.html', {'cases': cases, 'title': 'Civil Cases'})

def criminal_cases(request):
    cases = Case.objects.filter(case_category='Criminal')
    return render(request, 'case_list.html', {'cases': cases, 'title': 'Criminal Cases'})

def generate_case_pdf(request, case_id):
    case = get_object_or_404(Case, id=case_id)
    template_path = 'case_pdf.html'
    context = {'case': case}
    template = get_template(template_path)
    html = template.render(context)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="case_{case.cnr_number}.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF <pre>' + html + '</pre>')
    return response
