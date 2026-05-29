import os
import re

# Directory configuration
root_dir = r"c:\Downloaded Web Sites\wpocean.com\html\tf\canun-live"

# Pages to keep
pages_to_keep = {
    "index.html",
    "about.html",
    "contact.html",
    "blog.html",
    "practice.html",
    "case.html",
    "gallery.html"
}

# 1. Create gallery.html from case.html first, before cleaning up and deleting case.html.
case_path = os.path.join(root_dir, "case.html")
gallery_path = os.path.join(root_dir, "gallery.html")

if os.path.exists(case_path):
    with open(case_path, "r", encoding="utf-8") as f:
        case_content = f.read()
    
    # Let's replace the page header title and breadcrumbs for Gallery
    gallery_content = case_content
    # Replace breadcrumb title
    gallery_content = re.sub(
        r"<h2>Case Stadies</h2>",
        r"<h2>Our Gallery</h2>",
        gallery_content
    )
    # Replace breadcrumb item
    gallery_content = re.sub(
        r"<li><span>Resent Case Studies</span></li>",
        r"<li><span>Gallery</span></li>",
        gallery_content
    )
    
    # Replace the case section with gallery grid
    gallery_section_regex = r"(<!-- start wpo-case-section -->).*?(<!-- end case-section -->)"
    custom_gallery_section = """<!-- start wpo-case-section -->
        <section class="wpo-case-section section-padding">
            <div class="container">
                <div class="row align-items-center">
                    <div class="col-lg-6">
                        <div class="wpo-section-title">
                            <h2>Our Gallery & Chamber Insights</h2>
                            <p>A collection of highlights from our Supreme Court chambers, office environments, and litigation highlights.</p>
                        </div>
                    </div>
                </div>
                <div class="sortable-gallery">
                    <div class="row">
                        <div class="col-lg-12">
                            <div class="case-grids gallery-container clearfix">
                                <div class="grid" style="position: relative; float: left; width: 33.333%; padding: 15px; box-sizing: border-box;">
                                    <div class="img-holder" style="position: relative; overflow: hidden; border-radius: 8px;">
                                        <img src="assets/images/case/img-1.jpg" alt="Supreme Court chamber" style="width: 100%; transition: all 0.3s ease;">
                                        <div class="hover-content" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.6); opacity: 0; transition: all 0.3s ease; display: flex; align-items: center; justify-content: center;">
                                            <a class="theme-btn fancybox" href="assets/images/case/img-1.jpg" data-fancybox-group="gallery" style="color: #fff; border: 1px solid #fff; padding: 10px 20px; border-radius: 4px; text-decoration: none;">View Image</a>
                                        </div>
                                    </div>
                                </div>
                                <div class="grid" style="position: relative; float: left; width: 33.333%; padding: 15px; box-sizing: border-box;">
                                    <div class="img-holder" style="position: relative; overflow: hidden; border-radius: 8px;">
                                        <img src="assets/images/case/img-2.jpg" alt="Defence Colony Office" style="width: 100%; transition: all 0.3s ease;">
                                        <div class="hover-content" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.6); opacity: 0; transition: all 0.3s ease; display: flex; align-items: center; justify-content: center;">
                                            <a class="theme-btn fancybox" href="assets/images/case/img-2.jpg" data-fancybox-group="gallery" style="color: #fff; border: 1px solid #fff; padding: 10px 20px; border-radius: 4px; text-decoration: none;">View Image</a>
                                        </div>
                                    </div>
                                </div>
                                <div class="grid" style="position: relative; float: left; width: 33.333%; padding: 15px; box-sizing: border-box;">
                                    <div class="img-holder" style="position: relative; overflow: hidden; border-radius: 8px;">
                                        <img src="assets/images/case/img-3.jpg" alt="Advocate Chambers" style="width: 100%; transition: all 0.3s ease;">
                                        <div class="hover-content" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.6); opacity: 0; transition: all 0.3s ease; display: flex; align-items: center; justify-content: center;">
                                            <a class="theme-btn fancybox" href="assets/images/case/img-3.jpg" data-fancybox-group="gallery" style="color: #fff; border: 1px solid #fff; padding: 10px 20px; border-radius: 4px; text-decoration: none;">View Image</a>
                                        </div>
                                    </div>
                                </div>
                                <div class="grid" style="position: relative; float: left; width: 33.333%; padding: 15px; box-sizing: border-box;">
                                    <div class="img-holder" style="position: relative; overflow: hidden; border-radius: 8px;">
                                        <img src="assets/images/case/img-4.jpg" alt="Supreme Court of India" style="width: 100%; transition: all 0.3s ease;">
                                        <div class="hover-content" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.6); opacity: 0; transition: all 0.3s ease; display: flex; align-items: center; justify-content: center;">
                                            <a class="theme-btn fancybox" href="assets/images/case/img-4.jpg" data-fancybox-group="gallery" style="color: #fff; border: 1px solid #fff; padding: 10px 20px; border-radius: 4px; text-decoration: none;">View Image</a>
                                        </div>
                                    </div>
                                </div>
                                <div class="grid" style="position: relative; float: left; width: 33.333%; padding: 15px; box-sizing: border-box;">
                                    <div class="img-holder" style="position: relative; overflow: hidden; border-radius: 8px;">
                                        <img src="assets/images/case/img-5.jpg" alt="Consultation Session" style="width: 100%; transition: all 0.3s ease;">
                                        <div class="hover-content" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.6); opacity: 0; transition: all 0.3s ease; display: flex; align-items: center; justify-content: center;">
                                            <a class="theme-btn fancybox" href="assets/images/case/img-5.jpg" data-fancybox-group="gallery" style="color: #fff; border: 1px solid #fff; padding: 10px 20px; border-radius: 4px; text-decoration: none;">View Image</a>
                                        </div>
                                    </div>
                                </div>
                                <div class="grid" style="position: relative; float: left; width: 33.333%; padding: 15px; box-sizing: border-box;">
                                    <div class="img-holder" style="position: relative; overflow: hidden; border-radius: 8px;">
                                        <img src="assets/images/case/img-6.jpg" alt="Legal Briefing" style="width: 100%; transition: all 0.3s ease;">
                                        <div class="hover-content" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.6); opacity: 0; transition: all 0.3s ease; display: flex; align-items: center; justify-content: center;">
                                            <a class="theme-btn fancybox" href="assets/images/case/img-6.jpg" data-fancybox-group="gallery" style="color: #fff; border: 1px solid #fff; padding: 10px 20px; border-radius: 4px; text-decoration: none;">View Image</a>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <!-- Custom CSS styles for hover grid effects -->
            <style>
                .grid:hover .hover-content { opacity: 1 !important; }
                .grid:hover img { transform: scale(1.05); }
            </style>
        </section>
        <!-- end case-section -->"""
        
    gallery_content = re.sub(gallery_section_regex, custom_gallery_section, gallery_content, flags=re.DOTALL)
    
    with open(gallery_path, "w", encoding="utf-8") as f:
        f.write(gallery_content)
    print("gallery.html created from case.html.")

# 2. Process all kept files and replace details
for filename in pages_to_keep:
    filepath = os.path.join(root_dir, filename)
    if not os.path.exists(filepath):
        continue
    
    print(f"Patching {filename}...")
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()

    # Title tag replacement
    html = re.sub(
        r"<title>.*?</title>",
        "<title>Manvendra Pratap Singh & Associates — Advocates & Legal Consultants</title>",
        html,
        flags=re.IGNORECASE
    )

    # Clean up navigation menu (both desktop and mobile container use this list)
    # Search for the navbar list
    nav_pattern = r"(<ul class=\"nav navbar-nav mb-2 mb-lg-0\">).*?(</ul>)"
    nav_replacement = """<ul class="nav navbar-nav mb-2 mb-lg-0">
                                        <li><a href="index.html">Home</a></li>
                                        <li><a href="about.html">About</a></li>
                                        <li><a href="practice.html">Practice Area</a></li>
                                        <li><a href="case.html">Cases</a></li>
                                        <li><a href="gallery.html">Gallery</a></li>
                                        <li><a href="blog.html">Blog</a></li>
                                        <li><a href="contact.html">Contact</a></li>
                                    </ul>"""
    html = re.sub(nav_pattern, nav_replacement, html, flags=re.DOTALL)

    # Clean up topbar contact-intro info (Email, Phone, Address)
    contact_intro_pattern = r"(<div class=\"contact-intro\">).*?(</div>)"
    contact_intro_replacement = """<div class="contact-intro">
                                <ul>
                                    <li><i class="fi ti-location-pin"></i>A-464, Defence Colony, New Delhi</li>
                                    <li><i class="fi flaticon-email"></i> manavvats2@gmail.com</li>
                                    <li><i class="fi flaticon-phone-call"></i> <a href="tel:+917838165816" style="color: inherit;">+91 78381 65816</a></li>
                                </ul>
                            </div>"""
    html = re.sub(contact_intro_pattern, contact_intro_replacement, html, flags=re.DOTALL)

    # Clean up topbar contact-info (social channels & WhatsApp link)
    contact_info_pattern = r"(<div class=\"contact-info\">).*?(</div>)"
    contact_info_replacement = """<div class="contact-info">
                                <ul>
                                    <li><a href="about.html">About Us</a></li>
                                    <li><a href="contact.html">Contact Us</a></li>
                                    <li><a href="https://wa.me/917838165816" target="_blank" style="color: #25D366; font-weight: bold;"><i class="ti-mobile"></i> WhatsApp Chat</a></li>
                                </ul>
                            </div>"""
    html = re.sub(contact_info_pattern, contact_info_replacement, html, flags=re.DOTALL)

    # Clean up footer widgets
    footer_pattern = r"(<footer class=\"wpo-site-footer\">).*?(</footer>)"
    footer_replacement = """<footer class="wpo-site-footer">
            <div class="wpo-upper-footer">
                <div class="container">
                    <div class="row">
                        <div class="col col-lg-3 col-md-6 col-sm-12 col-12">
                            <div class="widget about-widget">
                                <div class="logo widget-title">
                                    <h3 style="color: #DFB362; font-family: 'Playfair Display', serif; font-size: 1.6rem; letter-spacing: 1px;">MPS & Associates</h3>
                                </div>
                                <p style="font-size: 0.9rem; line-height: 1.6; color: #a3a3a3;">Manvendra Pratap Singh & Associates is a premier legal firm providing legal representation for complex constitutional, corporate, civil, and criminal matters across India, including litigation at the Supreme Court of India.</p>
                            </div>
                        </div>
                        <div class="col col-lg-3 col-md-6 col-sm-12 col-12">
                            <div class="widget link-widget">
                                <div class="widget-title">
                                    <h3>Practice Areas</h3>
                                </div>
                                <ul>
                                    <li><a href="practice.html">Apex Litigation</a></li>
                                    <li><a href="practice.html">Corporate Insolvency</a></li>
                                    <li><a href="practice.html">Civil & Constitutional</a></li>
                                    <li><a href="practice.html">Criminal Defence</a></li>
                                    <li><a href="practice.html">Private Dispute Resolution</a></li>
                                </ul>
                            </div>
                        </div>
                        <div class="col col-lg-4 col-md-6 col-sm-12 col-12">
                            <div class="widget link-widget">
                                <div class="widget-title">
                                    <h3>Office Locations</h3>
                                </div>
                                <ul style="color: #a3a3a3; font-size: 0.85rem; line-height: 1.6;">
                                    <li style="margin-bottom: 12px; border-bottom: 1px solid rgba(255,255,255,0.05); padding-bottom: 8px;">
                                        <strong style="color: #DFB362;">Supreme Court Chamber:</strong><br>
                                        D-706, Additional Building, Supreme Court of India, New Delhi – 110001
                                    </li>
                                    <li>
                                        <strong style="color: #DFB362;">Defence Colony Office:</strong><br>
                                        A-464, Defence Colony, New Delhi – 110024
                                    </li>
                                </ul>
                            </div>
                        </div>
                        <div class="col col-lg-2 col-md-6 col-sm-12 col-12">
                            <div class="widget social-widget">
                                <div class="widget-title">
                                    <h3>Contact Info</h3>
                                </div>
                                <ul style="color: #a3a3a3; font-size: 0.85rem;">
                                    <li style="margin-bottom: 10px;"><a href="tel:+917838165816" style="color: inherit;"><i class="ti-headphone-alt" style="color: #DFB362; margin-right: 8px;"></i>+91 78381 65816</a></li>
                                    <li style="margin-bottom: 10px;"><a href="https://wa.me/917838165816" target="_blank" style="color: inherit;"><i class="ti-mobile" style="color: #25D366; margin-right: 8px;"></i>WhatsApp Chat</a></li>
                                    <li><a href="mailto:manavvats2@gmail.com" style="color: inherit;"><i class="ti-email" style="color: #DFB362; margin-right: 8px;"></i>Secure Email</a></li>
                                </ul>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="wpo-lower-footer">
                <div class="container">
                    <div class="row">
                        <div class="col col-xs-12">
                            <p class="copyright">Copyright &copy; 2026 Manvendra Pratap Singh & Associates. All Rights Reserved. Designed by <a href="https://kisusoft.com/" target="_blank" style="color: #DFB362; text-decoration: underline;">Kisusoft</a></p>
                        </div>
                    </div>
                </div>
            </div>
        </footer>"""
    html = re.sub(footer_pattern, footer_replacement, html, flags=re.DOTALL)

    # General replacements of text placeholders
    # 1. Firm Name / Vertex Chambers / Canun
    html = re.sub(r"Canun@gmail.com", "manavvats2@gmail.com", html, flags=re.IGNORECASE)
    html = re.sub(r"helloyou@gmail.com", "manavvats2@gmail.com", html, flags=re.IGNORECASE)
    html = re.sub(r"Vertex Chambers", "Manvendra Pratap Singh & Associates", html, flags=re.IGNORECASE)
    html = re.sub(r"Mertie Warrior", "Manvendra Pratap Singh", html)
    html = re.sub(r"Canun", "Manvendra Pratap Singh & Associates", html)

    # 2. General links replacements (redirect obsolete links)
    html = re.sub(r'href="attorneys(-single)?\.html"', 'href="about.html"', html)
    html = re.sub(r'href="faq\.html"', 'href="about.html"', html)
    html = re.sub(r'href="pricing\.html"', 'href="about.html"', html)
    html = re.sub(r'href="shop(-single)?\.html"', 'href="contact.html"', html)
    html = re.sub(r'href="cart\.html"', 'href="contact.html"', html)
    html = re.sub(r'href="checkout\.html"', 'href="contact.html"', html)
    html = re.sub(r'href="404\.html"', 'href="index.html"', html)
    html = re.sub(r'href="index-2\.html"', 'href="index.html"', html)
    html = re.sub(r'href="index-3\.html"', 'href="index.html"', html)
    html = re.sub(r'href="practice-s2\.html"', 'href="practice.html"', html)
    html = re.sub(r'href="practice-single\.html"', 'href="practice.html"', html)
    html = re.sub(r'href="case-single\.html"', 'href="case.html"', html)
    html = re.sub(r'href="blog-fullwidth\.html"', 'href="blog.html"', html)
    html = re.sub(r'href="blog-left-sidebar\.html"', 'href="blog.html"', html)
    html = re.sub(r'href="blog-single-fullwidth\.html"', 'href="blog.html"', html)
    html = re.sub(r'href="blog-single-left-sidebar\.html"', 'href="blog.html"', html)
    html = re.sub(r'href="blog-single\.html"', 'href="blog.html"', html)

    # Remove the shopping cart widget completely (since shop is removed)
    html = re.sub(r'<div class="mini-cart">.*?</div>\s*</div>', '</div>', html, flags=re.DOTALL)
    # Remove search toggles or search forms for simplicity
    html = re.sub(r'<div class="header-search-form-wrapper">.*?</div>\s*</div>', '</div>', html, flags=re.DOTALL)
    
    # 3. Clean up contacts on specific pages
    if filename == "contact.html":
        # Let's replace the contact addresses, phones, emails
        office_info_regex = r"(<div class=\"office-info-item\">.*?<div class=\"office-info-text\">.*?<h2>Address</h2>\s*<p>).*?(</p>.*?</div>.*?</div>)"
        # Supreme Court Chamber
        html = re.sub(
            r'<h2>Address</h2>\s*<p>.*?</p>',
            r'<h2>Supreme Court Chamber</h2><p style="font-size:0.9rem;">D-706, Additional Building, Supreme Court of India, New Delhi – 110001</p>',
            html
        )
        # Defence Colony Office (we can replace the Email widget with the second address)
        html = re.sub(
            r'<h2>Email Us</h2>\s*<p>.*?</p>\s*<p>.*?</p>',
            r'<h2>Defence Colony Office</h2><p style="font-size:0.9rem;">A-464, Defence Colony, New Delhi – 110024</p>',
            html
        )
        # Update Phone & Email block (replace phone calls block)
        html = re.sub(
            r'<h2>Call Now</h2>\s*<p>.*?</p>\s*<p>.*?</p>',
            r'<h2>Contact Channels</h2><p style="font-size:0.9rem;"><strong>Phone:</strong> +91 78381 65816<br><strong>Secure Email:</strong> manavvats2@gmail.com</p>',
            html
        )

        # Update the google map iframe
        html = re.sub(
            r'<iframe src="https://www.google.com/maps/embed\?pb=.*?"></iframe>',
            r'<iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3503.7431269986347!2d77.22851497621495!3d28.6074811756782!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x390cf15444ca944d%3A0xe54fb72506e789ee!2sSupreme%20Court%20of%20India!5e0!3m2!1sen!2sin!4v1716900000000!5m2!1sen!2sin" allowfullscreen="" style="border:0; width:100%; height:450px;"></iframe>',
            html
        )

    # 4. Integrate Floating Buttons right before </body>
    floating_buttons_html = """
    <!-- Floating Buttons (WhatsApp & Phone) -->
    <div class="floating-contact-buttons" style="position: fixed; bottom: 35px; right: 30px; z-index: 99999; display: flex; flex-direction: column; gap: 15px;">
        <!-- WhatsApp Floater -->
        <a href="https://wa.me/917838165816" target="_blank" style="background-color: #25D366; color: white; width: 55px; height: 55px; border-radius: 50%; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 12px rgba(0,0,0,0.3); transition: all 0.3s ease; text-decoration: none;" onmouseover="this.style.transform='scale(1.15)';" onmouseout="this.style.transform='scale(1)';" title="Chat on WhatsApp">
            <svg width="28" height="28" fill="white" viewBox="0 0 24 24">
                <path d="M12 2C6.48 2 2 6.48 2 12c0 2.17.76 4.21 2.06 5.87L3 22l4.3-1.02C8.79 21.6 10.37 22 12 22c5.52 0 10-4.48 10-10S17.52 2 12 2zm3.95 13.9c-.27.76-1.39 1.4-1.92 1.45-.48.05-.98.24-3.13-.64-2.75-1.13-4.52-3.93-4.66-4.11-.14-.18-1.12-1.48-1.12-2.83 0-1.34.7-2 1-2.32.22-.24.58-.36.93-.36.11 0 .21.01.3.01.27.01.41.03.59.46.23.56.78 1.91.85 2.05.07.14.12.31.02.51-.1.2-.15.31-.3.49-.15.18-.32.4-.46.54-.15.15-.31.32-.13.62.18.3.79 1.3 1.69 2.1.16.14.3.26.47.36.27.16.42.1.58-.08.16-.18.69-.8 1-.95.14-.07.28-.06.41.01.14.07.87.41 1.02.48.15.07.25.1.29.17.04.07.04.42-.08.76z"/>
            </svg>
        </a>
        <!-- Phone Floater -->
        <a href="tel:+917838165816" style="background-color: #DFB362; color: white; width: 55px; height: 55px; border-radius: 50%; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 12px rgba(0,0,0,0.3); transition: all 0.3s ease; text-decoration: none;" onmouseover="this.style.transform='scale(1.15)';" onmouseout="this.style.transform='scale(1)';" title="Call Now">
            <svg width="24" height="24" fill="white" viewBox="0 0 24 24">
                <path d="M6.62 10.79c1.44 2.83 3.76 5.15 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>
            </svg>
        </a>
    </div>
    """
    html = html.replace("</body>", f"{floating_buttons_html}\n</body>")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{filename} successfully updated.")

# 3. Delete other HTML/HTM files in the root directory
for f_entry in os.scandir(root_dir):
    if f_entry.is_file() and (f_entry.name.endswith(".html") or f_entry.name.endswith(".htm")):
        if f_entry.name not in pages_to_keep:
            try:
                os.remove(f_entry.path)
                print(f"Deleted unnecessary file: {f_entry.name}")
            except Exception as e:
                print(f"Error deleting {f_entry.name}: {e}")

print("Patcher execution completed.")
