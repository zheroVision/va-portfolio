#!/usr/bin/env python3
"""Generate a one-page, honest résumé PDF for Ronel Flamengco."""
import os
from fpdf import FPDF

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets", "resume", "Ronel_Flamengco_Resume.pdf")
EMAIL = "ronel.flamengco.va@gmail.com"

CHARCOAL = (43, 42, 39)
DEEP = (33, 31, 27)
TEAL = (138, 122, 94)
LIGHT = (205, 191, 166)
MUTED = (110, 106, 98)
LINE = (216, 208, 194)
CREAM = (243, 240, 234)


class Resume(FPDF):
    def __init__(self):
        super().__init__(format="A4", unit="mm")
        self.set_auto_page_break(True, 16)
        self.add_page()
        self.set_fill_color(*CHARCOAL)
        self.rect(0, 0, 210, 48, "F")
        self.set_text_color(*CREAM)
        self.set_font("Helvetica", "B", 23)
        self.set_xy(18, 13)
        self.cell(0, 9, "RONEL FLAMENGCO")
        self.set_text_color(*LIGHT)
        self.set_font("Helvetica", "B", 11.5)
        self.set_xy(18, 25)
        self.cell(0, 6, "Executive Virtual Assistant")
        self.set_text_color(*LIGHT)
        self.set_font("Helvetica", "", 8.5)
        self.set_xy(18, 35)
        self.cell(0, 5, f"{EMAIL}  |  Remote  |  US time zones  |  Part-time")

    def section(self, title):
        self.set_text_color(*TEAL)
        self.set_font("Helvetica", "B", 9.5)
        self.set_y(self.get_y() + 4)
        self.cell(0, 5.5, title.upper())
        y = self.get_y()
        self.set_draw_color(*TEAL)
        self.set_line_width(0.35)
        self.line(18, y + 2.4, 192, y + 2.4)
        self.ln(6)

    def body(self, text, size=8.8, color=MUTED, h=4.4, bold=False):
        self.set_text_color(*color)
        self.set_font("Helvetica", "B" if bold else "", size)
        self.multi_cell(0, h, text)
        self.ln(0.8)

    def bullet(self, text, size=8.6, color=MUTED):
        self.set_text_color(*color)
        self.set_font("Helvetica", "", size)
        x0 = self.get_x()
        self.cell(5, 4.4, "-")
        self.multi_cell(169, 4.4, text)
        self.ln(0.2)

    def role(self, title, dates):
        self.set_text_color(*CHARCOAL)
        self.set_font("Helvetica", "B", 11)
        self.cell(110, 6, title)
        self.set_font("Helvetica", "", 8.2)
        self.set_text_color(*MUTED)
        self.cell(82, 6, f"|  {dates}", align="R")
        self.ln(6)


def main():
    pdf = Resume()
    pdf.set_y(52)

    pdf.set_text_color(*CHARCOAL)
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "PROFILE")
    pdf.ln(7)
    pdf.body(
        "ICT teacher with eight years' experience and a Bachelor of Science in Computer Science, major in Internet Programming. "
        "Preparing to offer part-time, remote Executive Virtual Assistant support, combining administrative discipline, "
        "digital productivity and technical confidence.",
        size=9, color=(67, 80, 85), h=4.8, bold=False,
    )

    pdf.section("Core focus")
    for text in [
        "Administrative assistance: document preparation, data entry, email and calendar support, research and report preparation.",
        "Digital organisation: spreadsheet management, file structures, templates and clear documentation.",
        "Communication and planning: written updates, task organisation, time management and technical instruction.",
    ]:
        pdf.bullet(text)

    pdf.section("Experience")
    pdf.role("ICT Teacher", "2019-Present  |  8 years")
    pdf.set_font("Helvetica", "", 8.6)
    pdf.cell(0, 5, "St. Michael School By-the-Sea, Inc.")
    pdf.ln(2)
    pdf.multi_cell(0, 4.4, "Relevant responsibilities: planned and delivered ICT lessons; created and maintained digital learning materials; "
                          "used spreadsheets to organise records and prepare reports; documented processes and instructions; "
                          "supported students with technology and digital tasks; organised classroom and administrative information.")
    pdf.ln(1.0)

    pdf.section("Education")
    pdf.set_text_color(*CHARCOAL)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 5, "Bachelor of Science in Computer Science")
    pdf.ln(5.5)
    pdf.set_text_color(*MUTED)
    pdf.set_font("Helvetica", "", 8.8)
    pdf.cell(0, 4.8, "Major in Internet Programming  |  Institution: Universidad De Dagupan  |  Graduation year: 2008")
    pdf.ln(7)

    pdf.section("Tools and software")
    pdf.set_text_color(*CHARCOAL)
    pdf.set_font("Helvetica", "B", 8.4)
    pdf.cell(0, 4.6, "INTERMEDIATE")
    pdf.ln(5)
    pdf.set_text_color(*MUTED)
    pdf.set_font("Helvetica", "", 8.4)
    pdf.multi_cell(0, 4.4, "Microsoft Excel, Microsoft Word, Microsoft PowerPoint, Google Docs, Google Sheets, Gmail, Canva, Zoom, HTML and CSS, C Programming")
    pdf.ln(1.0)
    pdf.set_text_color(*CHARCOAL)
    pdf.set_font("Helvetica", "B", 8.4)
    pdf.cell(0, 4.6, "BASIC")
    pdf.ln(5)
    pdf.set_text_color(*MUTED)
    pdf.set_font("Helvetica", "", 8.4)
    pdf.multi_cell(0, 4.4, "Google Calendar, Trello, Notion, Slack")
    pdf.ln(1)

    pdf.section("Skills")
    pdf.set_text_color(*CHARCOAL)
    pdf.set_font("Helvetica", "B", 8.4)
    pdf.cell(0, 4.6, "ADMINISTRATIVE")
    pdf.ln(5)
    pdf.set_text_color(*MUTED)
    pdf.set_font("Helvetica", "", 8.4)
    pdf.multi_cell(0, 4.4, "Document preparation, data entry, research, email management, calendar management, meeting scheduling, report preparation, file organisation, spreadsheet management, travel arrangement planning, presentation creation, social media content creation")
    pdf.ln(1.5)
    pdf.set_text_color(*CHARCOAL)
    pdf.set_font("Helvetica", "B", 8.4)
    pdf.cell(0, 4.6, "TECHNICAL")
    pdf.ln(5)
    pdf.set_text_color(*MUTED)
    pdf.set_font("Helvetica", "", 8.4)
    pdf.multi_cell(0, 4.4, "HTML, CSS, C programming, basic website development, spreadsheet system development, desktop publishing")
    pdf.ln(1.5)
    pdf.set_text_color(*CHARCOAL)
    pdf.set_font("Helvetica", "B", 8.4)
    pdf.cell(0, 4.6, "COMMUNICATION AND ORGANISATION")
    pdf.ln(5)
    pdf.set_text_color(*MUTED)
    pdf.set_font("Helvetica", "", 8.4)
    pdf.multi_cell(0, 4.4, "Written communication, task organisation, time management, technical instruction, problem-solving, information management")

    pdf.section("Services prepared to offer")
    pdf.set_text_color(*MUTED)
    pdf.set_font("Helvetica", "", 8.4)
    pdf.multi_cell(0, 4.4, "Administrative assistance, email organisation, calendar and schedule support, meeting coordination, document formatting, "
                          "spreadsheet management, data entry, internet research, report preparation, presentation design, travel itinerary preparation "
                          "and digital file organisation. These are services I am prepared to offer, not a record of previous paid engagements.")

    pdf.set_text_color(*DEEP)
    pdf.set_font("Helvetica", "I", 7.6)
    pdf.ln(2)
    pdf.multi_cell(0, 4.0, "Note: This résumé states current, verifiable information. No certifications are held at this time. "
                          "It does not claim previous professional VA employment, clients, testimonials or business results.")
    pdf.output(OUT)
    print("Wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()