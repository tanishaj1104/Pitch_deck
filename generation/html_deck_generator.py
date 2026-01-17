def format_content_for_html(content):
    """Convert content to HTML-safe format, preserving formatting"""
    if not content or content == 'N/A':
        return '<p><em>Information not available</em></p>'
    
    # Escape HTML characters
    content = content.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    
    # Convert bullet points to proper HTML
    lines = content.split('\n')
    formatted_lines = []
    in_list = False
    
    for line in lines:
        line = line.strip()
        if line.startswith('*'):
            if not in_list:
                formatted_lines.append('<ul>')
                in_list = True
            formatted_lines.append(f'<li>{line[1:].strip()}</li>')
        elif line.startswith('-'):
            if not in_list:
                formatted_lines.append('<ul>')
                in_list = True
            formatted_lines.append(f'<li>{line[1:].strip()}</li>')
        else:
            if in_list:
                formatted_lines.append('</ul>')
                in_list = False
            if line:
                formatted_lines.append(f'<p>{line}</p>')
    
    if in_list:
        formatted_lines.append('</ul>')
    
    result = '\n'.join(formatted_lines)
    return result if result.strip() else '<p><em>Information not available</em></p>'


def generate_html_deck(company_name, deck_data):
    """Generate a professional one-page investor deck in HTML format"""
    
    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Investor Deck - """ + company_name + """</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: white;
            padding: 40px;
            color: #333;
        }
        
        .deck-container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
        }
        
        .header {
            grid-column: 1 / -1;
            border-bottom: 4px solid #00BCD4;
            padding-bottom: 20px;
            margin-bottom: 20px;
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
        }
        
        .header h1 {
            font-size: 48px;
            color: #003366;
            font-weight: bold;
        }
        
        .header-subtitle {
            font-size: 14px;
            color: #666;
            margin-top: 5px;
        }
        
        .header-date {
            text-align: right;
            font-size: 12px;
            color: #999;
        }
        
        .section {
            padding: 20px;
            border-left: 5px solid #00BCD4;
            background: #f9f9f9;
            break-inside: avoid;
        }
        
        .section.problem {
            border-left-color: #FF6600;
        }
        
        .section.solution {
            border-left-color: #4CAF50;
        }
        
        .section.market {
            border-left-color: #9C27B0;
        }
        
        .section.team {
            border-left-color: #E91E63;
        }
        
        .section.financials {
            border-left-color: #2196F3;
        }
        
        .section h3 {
            font-size: 14px;
            font-weight: bold;
            color: #003366;
            text-transform: uppercase;
            margin-bottom: 12px;
            letter-spacing: 1px;
        }
        
        .section p {
            font-size: 12px;
            line-height: 1.6;
            color: #555;
            margin-bottom: 8px;
        }
        
        .section ul {
            margin-left: 15px;
            margin-top: 8px;
        }
        
        .section li {
            font-size: 11px;
            line-height: 1.5;
            color: #666;
            margin-bottom: 5px;
            list-style-type: disc;
        }
        
        .section li:before {
            content: "■ ";
            color: #00BCD4;
            font-weight: bold;
            margin-right: 6px;
        }
        
        .section.problem li:before {
            color: #FF6600;
        }
        
        .section.solution li:before {
            color: #4CAF50;
        }
        
        .section.market li:before {
            color: #9C27B0;
        }
        
        .section.team li:before {
            color: #E91E63;
        }
        
        .section.financials li:before {
            color: #2196F3;
        }
        
        .sidebar {
            grid-column: 1 / -1;
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-top: 20px;
            padding-top: 20px;
            border-top: 2px solid #eee;
        }
        
        .sidebar-item {
            background: #f0f8ff;
            padding: 15px;
            border-radius: 4px;
            text-align: center;
        }
        
        .sidebar-label {
            font-size: 10px;
            color: #999;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 5px;
        }
        
        .sidebar-value {
            font-size: 18px;
            font-weight: bold;
            color: #00BCD4;
        }
        
        .footer {
            grid-column: 1 / -1;
            text-align: center;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            font-size: 10px;
            color: #999;
        }
        
        @media print {
            body {
                padding: 0;
            }
            .deck-container {
                padding: 20px;
            }
        }
    </style>
</head>
<body>
    <div class="deck-container">
        <div class="header">
            <div>
                <h1>""" + company_name + """</h1>
                <div class="header-subtitle">Investor Teaser Deck</div>
            </div>
            <div class="header-date">
                <div>""" + deck_data.get('date', 'January 2026') + """</div>
            </div>
        </div>
        
        <!-- Company Introduction -->
        <div class="section">
            <h3>Company</h3>
            """ + format_content_for_html(deck_data.get('company_intro', 'N/A')) + """
        </div>
        
        <!-- Problem -->
        <div class="section problem">
            <h3>Problem</h3>
            """ + format_content_for_html(deck_data.get('problem', 'N/A')) + """
        </div>
        
        <!-- Solution -->
        <div class="section solution">
            <h3>Solution</h3>
            """ + format_content_for_html(deck_data.get('solution', 'N/A')) + """
        </div>
        
        <!-- Market -->
        <div class="section market">
            <h3>Market</h3>
            """ + format_content_for_html(deck_data.get('market', 'N/A')) + """
        </div>
        
        <!-- Team -->
        <div class="section team">
            <h3>Team</h3>
            """ + format_content_for_html(deck_data.get('team', 'N/A')) + """
        </div>
        
        <!-- Financials -->
        <div class="section financials">
            <h3>Financials</h3>
            """ + format_content_for_html(deck_data.get('financials', 'N/A')) + """
        </div>
        
        <!-- Conclusion (spans full width) -->
        <div class="section" style="grid-column: 1 / -1;">
            <h3>Conclusion</h3>
            """ + format_content_for_html(deck_data.get('conclusion', 'N/A')) + """
        </div>
        
        <!-- Key Metrics Sidebar -->
        <div class="sidebar">
            <div class="sidebar-item">
                <div class="sidebar-label">Funding Raised</div>
                <div class="sidebar-value">""" + deck_data.get('funding_raised', 'TBD') + """</div>
            </div>
            <div class="sidebar-item">
                <div class="sidebar-label">Status</div>
                <div class="sidebar-value">""" + deck_data.get('economic_status', 'Active').split()[0] + """</div>
            </div>
            <div class="sidebar-item">
                <div class="sidebar-label">Stage</div>
                <div class="sidebar-value">Early</div>
            </div>
        </div>
        
        <div class="footer">
            <p>This document contains confidential information intended for authorized recipients only.</p>
        </div>
    </div>
</body>
</html>"""
    
    return html
