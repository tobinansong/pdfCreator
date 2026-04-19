from fpdf import FPDF
import pandas as pd

class FuturisticPDF(FPDF):
    def footer(self):
        # 1. Position the footer 15mm from bottom
        self.set_y(-15)
        
        # 2. Draw a dark decorative bar (Futuristic UI element)
        self.set_fill_color(30, 30, 30)  # Dark Charcoal
        self.rect(0, 282, 210, 15, 'F')   # Full width bar at the bottom
        
        # 3. Add a Gold "Power Line" accent above the bar
        self.set_draw_color(255, 215, 0) # Gold
        self.set_line_width(0.5)
        self.line(0, 282, 210, 282)
        
        # 4. Set font to a "tech" style (Courier/Helvetica)
        self.set_font("Courier", "I", 8)
        self.set_text_color(200, 200, 200) # Silver/Grey
        
        # 5. Page Number Text
        page_num = f"SYSTEM_NODE_0{self.page_no()} // DATA_READY"
        self.cell(0, 10, page_num, align="C")

# --- MAIN GENERATOR ---

# Use our new class instead of the standard FPDF
pdf = FuturisticPDF(orientation='P', unit='mm', format='A4')
pdf.set_auto_page_break(auto=True, margin=20)

df = pd.read_csv("topics.csv")

for index, row in df.iterrows():
    pdf.add_page()
    topic_name = row['Topic'] 
    
    # Topic Header
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 10, "ACCESSING TOPIC_DATA...", ln=True) 
    
    # Topic Title
    pdf.set_font("Helvetica", "B", 26)
    pdf.set_text_color(255, 215, 0) # Gold Title
    pdf.cell(0, 20, str(topic_name).upper(), ln=True)
    
    # Bold Gold Dashed Line
    pdf.set_draw_color(255, 215, 0)
    pdf.set_line_width(1)
    pdf.set_dash_pattern(dash=3, gap=2)
    pdf.line(10, 42, 200, 42)
    pdf.set_dash_pattern(dash=0, gap=0) # Reset dash

    # --- BODY SECTION: 10mm SPACED LINES ---
    # Set the style for the grid lines
    pdf.set_draw_color(0, 0, 0) # Subtle grey
    pdf.set_line_width(0.5)           # Thin "hairline" width
    
    # The Loop: 
    # Starts at 50mm (below the header)
    # Ends at 270mm (above the footer)
    # Spacing is exactly 10mm
    for y in range(50, 271, 10):
        pdf.line(10, y, 200, y) # Draw from left margin to right margin



pdf.output("futuristic_report.pdf")
print("Futuristic PDF Online.")