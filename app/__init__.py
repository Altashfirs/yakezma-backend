import os
from flask import Flask, request, jsonify, make_response
from .config import Config
from .utils.db import init_db_pool, close_db

# Import Blueprints
from app.routes.artikel_gambar_routes import bp_artikel_gambar
from app.routes.home_yakesma_routes import bp_home_yakesma
from app.routes.banner_routes import bp_banner
from app.routes.program_yakesma_routes import bp_program_yakesma
from app.routes.artikel_yakesma_routes import bp_artikel_yakesma
from app.routes.home_about_sections_routes import bp_home_about_sections
from app.routes.tentang_kami_donation_accounts_routes import bp_tentang_kami_donation_accounts
from app.routes.tentang_kami_profile_routes import bp_tentang_kami_profile
from app.routes.tentang_kami_team_members_routes import bp_tentang_kami_team_members
from app.routes.home_partnerships_routes import bp_home_partnerships
from app.routes.home_galeri_kegiatan_routes import bp_home_galeri_kegiatan
from app.routes.home_berita_dan_kegiatan_routes import bp_home_berita_dan_kegiatan
from app.routes.artikel_pencarian_routes import bp_artikel_pencarian
from app.routes.home_program_routes import bp_home_program
from app.routes.artikel_kategori_routes import bp_artikel_kategori
from app.routes.download_annual_reports_routes import bp_download_annual_reports
from app.routes.download_magazines_routes import bp_download_magazines
from app.routes.download_zakat_guides_routes import bp_download_zakat_guides
from app.routes.download_reports_routes import bp_download_reports
from app.routes.contact_info_routes import bp_contact_info
from app.routes.branch_info_routes import bp_branch_info
from app.routes.media_sosial_routes import bp_media_sosial
from app.routes.web_visitors_routes import bp_web_visitors
from app.routes.role_routes import bp_role
from app.routes.user_routes import bp_user
from app.routes.auth_routes import bp_auth


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.logger.setLevel('DEBUG')

    # ✅ Allowed origins (CORS whitelist)
    allowed_origins = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://yakesmababel.id",
        "https://yakesmababel.id",
        "http://admin.yakesmababel.id",
        "https://admin.yakesmababel.id"
    ]

    # ✅ Manual CORS Middleware
    @app.after_request
    def apply_cors(response):
        origin = request.headers.get('Origin')
        if origin in allowed_origins:
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Vary"] = "Origin"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Authorization, Content-Type"
        response.headers["Access-Control-Allow-Credentials"] = "true"
        response.headers["Access-Control-Max-Age"] = "86400"
        return response

    # ✅ Handle preflight requests globally (so 204 instead of 404/500)
    @app.before_request
    def handle_preflight():
        if request.method == "OPTIONS":
            response = make_response()
            response.status_code = 204
            return apply_cors(response)

    # ✅ Initialize DB Pool
    try:
        with app.app_context():
            init_db_pool(app)
            app.logger.info(f"DB pool initialized (PID {os.getpid()})")
    except Exception as e:
        app.logger.error(f"DB init error: {e}")
        raise

    app.teardown_appcontext(close_db)

    # ✅ Register Blueprints
    app.register_blueprint(bp_artikel_gambar, url_prefix='/api/artikel_gambar')
    app.register_blueprint(bp_home_yakesma, url_prefix='/api/home_yakesma')
    app.register_blueprint(bp_banner, url_prefix='/api/banner')
    app.register_blueprint(bp_program_yakesma, url_prefix='/api/program_yakesma')
    app.register_blueprint(bp_artikel_yakesma, url_prefix='/api/artikel_yakesma')
    app.register_blueprint(bp_home_about_sections, url_prefix='/api/home_about_sections')
    app.register_blueprint(bp_tentang_kami_donation_accounts, url_prefix='/api/tentang_kami_donation_accounts')
    app.register_blueprint(bp_tentang_kami_profile, url_prefix='/api/tentang_kami_profile')
    app.register_blueprint(bp_tentang_kami_team_members, url_prefix='/api/tentang_kami_team_members')
    app.register_blueprint(bp_home_partnerships, url_prefix='/api/home_partnerships')
    app.register_blueprint(bp_home_galeri_kegiatan, url_prefix='/api/home_galeri_kegiatan')
    app.register_blueprint(bp_home_berita_dan_kegiatan, url_prefix='/api/home_berita_dan_kegiatan')
    app.register_blueprint(bp_artikel_pencarian, url_prefix='/api/artikel_pencarian')
    app.register_blueprint(bp_home_program, url_prefix='/api/home_program')
    app.register_blueprint(bp_artikel_kategori, url_prefix='/api/artikel_kategori')
    app.register_blueprint(bp_download_annual_reports, url_prefix='/api/download_annual_reports')
    app.register_blueprint(bp_download_magazines, url_prefix='/api/download_magazines')
    app.register_blueprint(bp_download_zakat_guides, url_prefix='/api/download_zakat_guides')
    app.register_blueprint(bp_download_reports, url_prefix='/api/download_reports')
    app.register_blueprint(bp_contact_info, url_prefix='/api/contact_info')
    app.register_blueprint(bp_branch_info, url_prefix='/api/branch_info')
    app.register_blueprint(bp_media_sosial, url_prefix='/api/media_sosial')
    app.register_blueprint(bp_web_visitors, url_prefix='/api')
    app.register_blueprint(bp_role, url_prefix='/api/role')
    app.register_blueprint(bp_user, url_prefix='/api/users')
    app.register_blueprint(bp_auth, url_prefix='/api/auth')

    return app
