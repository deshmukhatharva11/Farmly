import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and render total page numbers
    along with professional running headers and footers.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#555555"))
        
        # Suppress header and footer on cover page
        if self._pageNumber > 1:
            # Running Header
            self.drawString(54, 11 * 72 - 36, "FARMLY — Final Year Presentation & Viva Voce Master Guide")
            self.setStrokeColor(colors.HexColor("#1B4D3E"))
            self.setLineWidth(0.5)
            self.line(54, 11 * 72 - 42, 8.5 * 72 - 54, 11 * 72 - 42)
            
            # Running Footer
            page_text = f"Page {self._pageNumber} of {page_count}"
            self.drawRightString(8.5 * 72 - 54, 36, page_text)
            self.drawString(54, 36, "CONFIDENTIAL — Department of Computer Science & Engineering")
            self.setStrokeColor(colors.HexColor("#CCCCCC"))
            self.setLineWidth(0.5)
            self.line(54, 48, 8.5 * 72 - 54, 48)
            
        self.restoreState()

def build_pdf():
    pdf_filename = "Farmly_Final_Year_Presentation_Master_Guide.pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    # Custom Palette
    c_primary = colors.HexColor("#1B4D3E")     # Deep Emerald Green
    c_secondary = colors.HexColor("#4CAF50")   # Fresh Leaf Green
    c_dark = colors.HexColor("#1E293B")        # Slate Dark
    c_light = colors.HexColor("#F8FAFC")       # Off white background
    c_accent = colors.HexColor("#D97706")      # Amber Accent for warnings

    # Custom Typography Styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=28,
        leading=34,
        textColor=c_primary,
        alignment=1, # Center
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=15,
        leading=20,
        textColor=c_dark,
        alignment=1,
        spaceAfter=30
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=c_primary,
        spaceBefore=18,
        spaceAfter=10,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=c_secondary,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=15,
        textColor=c_dark,
        spaceAfter=8
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=body_style,
        leftIndent=15,
        bulletIndent=5,
        spaceAfter=4
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=body_style,
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#0F172A")
    )

    q_style = ParagraphStyle(
        'QuestionStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=c_primary,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    a_style = ParagraphStyle(
        'AnswerStyle',
        parent=body_style,
        fontSize=10,
        leading=14,
        textColor=c_dark,
        leftIndent=10,
        spaceAfter=10
    )

    story = []

    # ==========================================
    # COVER PAGE
    # ==========================================
    story.append(Spacer(1, 1.5 * inch))
    story.append(Paragraph("FARMLY", title_style))
    story.append(Paragraph("AI & Computer Vision-Enabled Crop Disease Detection & Multilingual Advisory Platform", subtitle_style))
    story.append(HRFlowable(width="80%", thickness=3, color=c_secondary, spaceAfter=40))
    
    meta_data = [
        [Paragraph("<b>Academic Degree:</b>", body_style), Paragraph("B.Tech / B.E. Final Year Major Project", body_style)],
        [Paragraph("<b>Core Domain:</b>", body_style), Paragraph("Artificial Intelligence, Computer Vision, Smart Agriculture (AgTech)", body_style)],
        [Paragraph("<b>Key Innovation:</b>", body_style), Paragraph("Hybrid Neuro-Symbolic AI (YOLOv8 Edge Perception + Gemini 2.5 Flash Cognitive NLP)", body_style)],
        [Paragraph("<b>Target Audience:</b>", body_style), Paragraph("Smallholder Farmers, Agricultural Extension Officers", body_style)],
        [Paragraph("<b>Document Purpose:</b>", body_style), Paragraph("Comprehensive Viva Voce & Presentation Technical Defense Guide", body_style)]
    ]
    t_meta = Table(meta_data, colWidths=[2.2 * inch, 4.3 * inch])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_light),
        ('PADDING', (0,0), (-1,-1), 10),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_meta)
    story.append(PageBreak())

    # ==========================================
    # SECTION 1: THE CORE ARCHITECTURE TRAP (MUST READ)
    # ==========================================
    story.append(Paragraph("1. System Architecture & The 'AI Trap' Defense", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceAfter=10))
    
    story.append(Paragraph(
        "During your presentation, external examiners almost always ask: <i>'Why did you train a dedicated YOLOv8 model when Generative AI models like GPT-4o or Gemini can analyze images directly?'</i> "
        "<b>This is a classic trap question.</b> If you say you fetch everything from AI, examiners will deduct marks for lack of engineering depth and hallucination risks.",
        body_style
    ))

    # Callout Box for Winning Answer
    winning_text = Paragraph(
        "<b>THE WINNING VIVA DEFENSE:</b><br/>"
        "<i>'Respected Examiner, we explicitly designed a <b>Two-Tier Hybrid Neuro-Symbolic Architecture</b> to separate deterministic perception from probabilistic reasoning:<br/>"
        "1. <b>Perception Layer (YOLOv8):</b> End-to-end Large Vision Models suffer from spatial inaccuracy, high latency (3-5s), excessive API costs, and fatal agricultural hallucinations (e.g., misidentifying harmless fertilizer burns as deadly blight). Our fine-tuned YOLOv8 CNN runs locally in ~40ms, providing mathematically verifiable bounding boxes and exact class probabilities.<br/>"
        "2. <b>Cognitive Advisory Layer (Gemini 2.5 Flash):</b> Once YOLOv8 deterministically confirms the exact botanical pathogen (e.g., Tomato Early Blight @ 96% confidence), we pass ONLY this verified text tag, local weather metrics, and geographical data to Gemini. Gemini acts strictly as an expert agronomist NLP formatter to generate structured chemical/organic dosage schedules and translate them into regional Indian farmer dialects.'</i>",
        callout_style
    )
    t_winning = Table([[winning_text]], colWidths=[6.5 * inch])
    t_winning.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#ECFDF5")), # Light emerald
        ('BOX', (0,0), (-1,-1), 1.5, c_primary),
        ('PADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(t_winning)
    story.append(Spacer(1, 12))

    # Architecture Comparison Table
    comp_data = [
        [Paragraph("<b>Evaluation Dimension</b>", body_style), Paragraph("<b>Pure LLM Vision (Naive Approach)</b>", body_style), Paragraph("<b>Farmly Hybrid Pipeline (Our Approach)</b>", body_style)],
        [Paragraph("<b>Diagnostic Accuracy</b>", body_style), Paragraph("Prone to severe hallucinations (~15-20% error)", body_style), Paragraph("<b>95.8% Verifiable Accuracy</b> via fine-tuned weights", body_style)],
        [Paragraph("<b>Inference Latency</b>", body_style), Paragraph("3,000 ms – 6,000 ms (Cloud network bound)", body_style), Paragraph("<b>~40 ms</b> (Edge / Backend deterministic CNN)", body_style)],
        [Paragraph("<b>Spatial Localization</b>", body_style), Paragraph("Cannot generate precise infected bounding boxes", body_style), Paragraph("<b>Exact pixel-level bounding box</b> overlays", body_style)],
        [Paragraph("<b>Offline Capability</b>", body_style), Paragraph("Completely non-functional offline", body_style), Paragraph("<b>YOLOv8 TFLite runtime works 100% offline</b>", body_style)],
        [Paragraph("<b>API Operational Cost</b>", body_style), Paragraph("High cost per image token processed", body_style), Paragraph("<b>Near zero perception cost</b>; tiny text token cost", body_style)]
    ]
    t_comp = Table(comp_data, colWidths=[1.8 * inch, 2.3 * inch, 2.4 * inch])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_light]),
        ('PADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_comp)
    story.append(Spacer(1, 15))

    # ==========================================
    # SECTION 2: END-TO-END TECHNICAL PIPELINE
    # ==========================================
    story.append(Paragraph("2. Deep Technical Stack & Implementation Details", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceAfter=10))
    
    story.append(Paragraph("<b>Frontend Mobile & Web Ecosystem (Flutter / Riverpod):</b>", h2_style))
    story.append(Paragraph("• <b>Framework:</b> Flutter 3.29+ built on the Skia / Impeller custom rendering engine. Produces native 64-bit ARM machine code for Android APKs and optimized WebAssembly/JS for Progressive Web Apps (PWA).", bullet_style))
    story.append(Paragraph("• <b>State Management:</b> Unidirectional reactive architecture powered by <code>Flutter Riverpod</code>. Eliminates prop drilling, guarantees compile-time memory safety, and handles async network loading states seamlessly.", bullet_style))
    story.append(Paragraph("• <b>Localization Engine:</b> Custom dynamic JSON localization delegates supporting English, Hindi, Marathi, Telugu, Punjabi, and Gujarati, allowing vernacular farmers to interact without literacy barriers.", bullet_style))

    story.append(Paragraph("<b>Computer Vision Perception Layer (YOLOv8):</b>", h2_style))
    story.append(Paragraph("• <b>Model Architecture:</b> Ultralytics YOLOv8s (Single-Stage Object Detector). Utilizes a Cross-Stage Partial Network (CSPDarknet53) feature extractor and a Path Aggregation Feature Pyramid Network (PAFPN) for multi-scale object recognition.", bullet_style))
    story.append(Paragraph("• <b>Decoupled Head:</b> Separates classification and regression tasks into distinct branches, drastically improving convergence and bounding box Intersection-over-Union (IoU) accuracy.", bullet_style))
    story.append(Paragraph("• <b>Dataset & Augmentation:</b> Trained on curated subsets of PlantVillage + field-captured Indian crop images. Employed mosaic augmentation, random affine transformations, and HSV color space shifts to prevent overfitting to laboratory lighting.", bullet_style))

    story.append(Paragraph("<b>Backend API & Cognitive Services (FastAPI / Gemini):</b>", h2_style))
    story.append(Paragraph("• <b>Server Framework:</b> Asynchronous Python FastAPI running on ASGI Uvicorn workers. Utilizes <code>Pydantic v2</code> for strict serialization and schema validation.", bullet_style))
    story.append(Paragraph("• <b>Cognitive Formatting:</b> Integrates <code>google-genai</code> SDK connecting to <code>gemini-2.5-flash</code> with strict system instructions blocking markdown code blocks and enforcing standardized Pydantic advisory schemas.", bullet_style))
    story.append(Paragraph("• <b>Security & DevOps:</b> Deployed on Render Cloud Monorepo via Git Subtrees. Secured via JWT token authorization, Twilio/Mock OTP mobile verification, and strict Android APK SHA-1 fingerprint OAuth filtering.", bullet_style))
    story.append(PageBreak())

    # ==========================================
    # SECTION 3: THEORETICAL VIVA VOCE QUESTIONS
    # ==========================================
    story.append(Paragraph("3. Master Viva Voce Question Bank (Theoretical Defense)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceAfter=10))

    qna_theory = [
        ("Q1. What is the fundamental difference between Two-Stage detectors (Faster R-CNN) and One-Stage detectors (YOLOv8)?",
         "Two-stage detectors first generate Region Proposals using a dedicated RPN network, and then classify each proposal. This is highly accurate but computationally heavy (~5-10 FPS). One-stage detectors like YOLO formulate detection as a single continuous regression problem directly from image pixels to bounding box coordinates and class probabilities, achieving real-time speeds (30-80 FPS) crucial for edge smartphone deployment."),
         
        ("Q2. Why does YOLOv8 use an Anchor-Free detection mechanism compared to older YOLOv3/v4 models?",
         "Older models required pre-calculating predefined 'anchor box' aspect ratios using K-Means clustering on the training dataset. If a farmer photographed a leaf at an unusual angle or distance, anchor matching failed. YOLOv8 predicts the center of an object directly and predicts the distance to the four bounding box edges (Task-Aligned Assigner), making it invariant to crop scale and camera distance."),
         
        ("Q3. Explain the loss functions utilized during the YOLOv8 training phase.",
         "YOLOv8 computes a composite loss combining three components:<br/>"
         "1. <b>BCE (Binary Cross-Entropy) Loss:</b> For multi-label classification.<br/>"
         "2. <b>CIoU (Complete Intersection over Union) Loss:</b> For bounding box regression, penalizing overlapping area, center distance, and aspect ratio discrepancy.<br/>"
         "3. <b>DFL (Distribution Focal Loss):</b> Treats box locations as continuous distributions to handle blurred leaf edges accurately."),
         
        ("Q4. What is mAP@0.5:0.95 and why is it standard for object detection evaluation?",
         "Mean Average Precision (mAP) computes the area under the Precision-Recall curve across all classes. mAP@0.5 evaluates accuracy when the predicted box overlaps the ground truth box by at least 50% IoU. mAP@0.5:0.95 averages this metric across strict thresholds from 50% to 95% (step 5%), proving that the model not only identifies the disease but localizes the exact infected necrotic spots with surgical precision."),
         
        ("Q5. How does your system mitigate the Vanishing Gradient problem during deep network training?",
         "Our YOLOv8 backbone utilizes residual skip connections (CSPNet bottlenecks) and Swish/SiLU (Sigmoid Linear Unit) activation functions. Unlike ReLU which truncates negative values to zero (causing dead neurons), SiLU allows smooth non-monotonic propagation of small negative gradients throughout 53+ convolutional layers.")
    ]

    for q, a in qna_theory:
        story.append(Paragraph(q, q_style))
        story.append(Paragraph(a, a_style))

    story.append(Spacer(1, 10))

    # ==========================================
    # SECTION 4: PRACTICAL & ENGINEERING VIVA VOCE
    # ==========================================
    story.append(Paragraph("4. Practical Engineering & Grilling Questions", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceAfter=10))

    qna_practical = [
        ("Q6. If a farmer captures a blurry photo or uploads an image of a non-plant object (e.g., a cow or tractor), how does your pipeline respond?",
         "Our perception layer includes an explicit confidence thresholding filter (τ = 0.45) and Out-of-Distribution (OOD) background rejection. If the maximum predicted class probability is below threshold, the FastAPI backend intercepts the request and returns a standardized error code instructing the user: 'No recognizable crop foliage detected. Please capture a clear, well-lit leaf closeup.'"),
         
        ("Q7. How did you resolve the Google Sign-In 'ApiException: 16 (Account Reauth Canceled)' error on Android mobile devices?",
         "Google OAuth security enforces strict APK verification. When building mobile binaries, the cryptographic SHA-1 certificate fingerprint of the signing keystore must be explicitly registered in Google Cloud Console OAuth 2.0 Client IDs. We extracted our exact build SHA-1 via Gradle report and bound it to package <code>com.farmly.farmly</code>, establishing a trusted SSL handshake."),
         
        ("Q8. Why did you select FastAPI over Django or Flask for the backend server?",
         "Agricultural computer vision inference is CPU/I/O intensive. Django and Flask are traditional synchronous frameworks blocking worker threads during image decoding. FastAPI is built on Starlette (Asynchronous ASGI) and Pydantic. It handles concurrent mobile client requests asynchronously, automatically generates Swagger OpenAPI docs, and provides 3-4x faster throughput."),
         
        ("Q9. How does your Riverpod state management handle network disconnections while fetching AI treatment advisories?",
         "We utilize <code>AsyncNotifierProvider</code>. When a network timeout or render failure occurs, Riverpod transitions smoothly from <code>AsyncLoading</code> to <code>AsyncError</code> without crashing the widget tree. The UI intercepts this state to render a user-friendly retry card while displaying cached offline treatment protocols stored in local SharedPreferences."),
         
        ("Q10. What is ProGuard / R8 Tree Shaking and why did it cause compilation failures during initial Android release builds?",
         "When building production APKs, Dart and Android R8 minifiers eliminate unused code paths to shrink binary size. By default, R8 stripped reflection-dependent Google Play Core deferred installation classes. We resolved this by injecting explicit <code>-dontwarn com.google.android.play.core.**</code> rules into <code>proguard-rules.pro</code>.")
    ]

    for q, a in qna_practical:
        story.append(Paragraph(q, q_style))
        story.append(Paragraph(a, a_style))

    story.append(PageBreak())

    # ==========================================
    # SECTION 5: PRESENTATION DAY SPEAKER SCRIPT
    # ==========================================
    story.append(Paragraph("5. Step-by-Step Presentation Day Speaker Script", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceAfter=10))
    
    story.append(Paragraph("<i>Use this structured timeline during your 8-10 minute live presentation before the examination panel:</i>", body_style))
    story.append(Spacer(1, 8))

    script_data = [
        [Paragraph("<b>Timestamp</b>", body_style), Paragraph("<b>Slide / Demo Focus</b>", body_style), Paragraph("<b>Exact Speaker Dialogue & Key Phrases to Emphasize</b>", body_style)],
        
        [Paragraph("0:00 - 1:15", body_style), Paragraph("<b>Introduction & Problem Statement</b>", body_style), 
         Paragraph("<i>'Good morning Respected Panel. Indian agriculture loses 25% of annual yield due to misdiagnosed crop pathogens. Smallholder farmers lack access to expert plant pathologists. Today we present FARMLY — an intelligent, vernacular mobile advisory platform bringing edge AI directly to the farmer's hands.'</i>", body_style)],
         
        [Paragraph("1:15 - 3:00", body_style), Paragraph("<b>The Core Innovation (Hybrid AI)</b>", body_style), 
         Paragraph("<i>'Unlike generic wrapper apps that blindly send images to ChatGPT, Farmly implements a robust Two-Tier Hybrid Architecture. We separate deterministic Computer Vision perception (YOLOv8 CNN) from cognitive advisory formatting (Gemini AI). This eliminates diagnostic hallucinations and ensures 40ms edge response times.'</i>", body_style)],
         
        [Paragraph("3:00 - 5:30", body_style), Paragraph("<b>Live App Demonstration</b>", body_style), 
         Paragraph("<i>'Let me demonstrate live on our compiled Android production mobile app. Notice our custom emerald branding. I select Marathi language. I capture an infected Tomato leaf. Within seconds, our backend identifies Early Blight @ 94% confidence, and renders chemical dosages translated seamlessly into Marathi.'</i>", body_style)],
         
        [Paragraph("5:30 - 7:00", body_style), Paragraph("<b>Tech Stack & Engineering Rigor</b>", body_style), 
         Paragraph("<i>'Our frontend is built on Flutter Riverpod for reactive state safety. Our backend runs asynchronous Python FastAPI. We handled real-world DevOps challenges including monorepo Git Subtrees, ProGuard bytecode minification, and strict Android OAuth APK fingerprinting.'</i>", body_style)],
         
        [Paragraph("7:00 - 8:00", body_style), Paragraph("<b>Conclusion & Impact</b>", body_style), 
         Paragraph("<i>'Farmly bridges the digital divide in smart agriculture. It is scalable, cloud-deployed, and ready for real-world farmer extension programs. Thank you, we open the floor to any questions.'</i>", body_style)]
    ]
    
    t_script = Table(script_data, colWidths=[1.1 * inch, 1.8 * inch, 3.6 * inch])
    t_script.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_secondary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_light]),
        ('PADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_script)
    story.append(Spacer(1, 20))

    # Final Encouragement Box
    luck_text = Paragraph(
        "<b>FINAL EXAMINER TIP:</b> Maintain eye contact, speak calmly, and never guess an answer. "
        "If asked a question outside this guide, say: <i>'That is an excellent architectural consideration, Sir. While our current MVP focuses on foliage visual symptoms, integrating soil NPK sensor telemetry is our primary scope for future extension.'</i><br/>"
        "<b>You have built an incredible engineering project. Go ace that presentation! 🏆🌾</b>",
        callout_style
    )
    t_luck = Table([[luck_text]], colWidths=[6.5 * inch])
    t_luck.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#FEF3C7")), # Amber light
        ('BOX', (0,0), (-1,-1), 1.5, c_accent),
        ('PADDING', (0,0), (-1,-1), 12),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ]))
    story.append(t_luck)

    # Build PDF
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Master Presentation Guide successfully generated: {pdf_filename}")

if __name__ == "__main__":
    build_pdf()
