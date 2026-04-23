"""
Unit Tests for AI Phishing Detection System
Run: python -m pytest tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from detector import PhishingDetector, URLFeatureExtractor, PhishingScorer

detector = PhishingDetector()
extractor = URLFeatureExtractor()


# ─────────────────────────────────────────────
#  URL TESTS
# ─────────────────────────────────────────────

class TestURLDetection:

    def test_safe_google(self):
        result = detector.analyze_url("https://www.google.com")
        assert result.risk_level in ["LOW", "MEDIUM"]
        assert result.risk_score < 50

    def test_safe_github(self):
        result = detector.analyze_url("https://github.com/user/repo")
        assert result.risk_score < 40

    def test_phishing_ip_url(self):
        result = detector.analyze_url("http://192.168.1.1/paypal/login")
        assert result.risk_score >= 25
        assert any("IP" in ind for ind in result.indicators)

    def test_phishing_suspicious_tld(self):
        result = detector.analyze_url("http://paypal-verify.tk/login")
        assert result.risk_score >= 50

    def test_phishing_brand_in_subdomain(self):
        result = detector.analyze_url("http://paypal.evil-site.com/confirm")
        assert result.risk_score >= 50
        assert any("subdomain" in ind.lower() for ind in result.indicators)

    def test_phishing_url_shortener(self):
        result = detector.analyze_url("http://bit.ly/abc123")
        assert any("shortener" in ind.lower() for ind in result.indicators)

    def test_no_https(self):
        result = detector.analyze_url("http://www.example.com")
        assert any("HTTPS" in ind for ind in result.indicators)

    def test_at_symbol_url(self):
        result = detector.analyze_url("http://legit.com@phishing.com/page")
        assert any("@" in ind for ind in result.indicators)

    def test_long_url(self):
        long_url = "https://example.com/" + "a" * 100
        result = detector.analyze_url(long_url)
        assert any("long" in ind.lower() for ind in result.indicators)

    def test_high_entropy_domain(self):
        result = detector.analyze_url("http://xkq7mzp2.ru/login")
        assert result.features["entropy"] > 3.5


# ─────────────────────────────────────────────
#  EMAIL TESTS
# ─────────────────────────────────────────────

class TestEmailDetection:

    SAFE_EMAIL = """From: newsletter@github.com
Subject: Your GitHub digest for this week

Hi there,
Here is your weekly digest of GitHub activity.
Visit https://github.com for more.
"""

    PHISHING_EMAIL = """From: security@paypa1-verify.com
Subject: URGENT: Your account has been suspended!

Dear Customer,

Your PayPal account has been suspended due to unusual activity.
You must verify your identity immediately or your account will be permanently closed.

Click here to restore access: http://paypal-restore.tk/login?ref=urgent

Act within 24 hours or lose access forever.

PayPal Security Team
"""

    def test_safe_email_low_risk(self):
        result = detector.analyze_email(self.SAFE_EMAIL)
        assert result.risk_score < 50

    def test_phishing_email_high_risk(self):
        result = detector.analyze_email(self.PHISHING_EMAIL)
        assert result.risk_score >= 40

    def test_urgent_language_detected(self):
        result = detector.analyze_email(self.PHISHING_EMAIL)
        assert result.features["has_urgent_language"] is True

    def test_urls_extracted(self):
        result = detector.analyze_email(self.PHISHING_EMAIL)
        assert len(result.features["urls_found"]) >= 1

    def test_safe_email_urls_extracted(self):
        result = detector.analyze_email(self.SAFE_EMAIL)
        assert "https://github.com" in result.features["urls_found"]


# ─────────────────────────────────────────────
#  FEATURE EXTRACTOR TESTS
# ─────────────────────────────────────────────

class TestFeatureExtraction:

    def test_entropy_calculation(self):
        features = extractor.extract("http://aaaaaa.com")
        low_entropy = features.entropy
        features2 = extractor.extract("http://xkq7mzp2.com")
        assert features2.entropy > low_entropy

    def test_dot_counting(self):
        features = extractor.extract("http://sub.sub.sub.domain.com/path")
        assert features.num_dots >= 4

    def test_https_detection(self):
        f1 = extractor.extract("https://example.com")
        f2 = extractor.extract("http://example.com")
        assert f1.has_https is True
        assert f2.has_https is False

    def test_ip_detection(self):
        f = extractor.extract("http://192.168.1.1/page")
        assert f.has_ip is True

    def test_tld_extraction(self):
        f = extractor.extract("http://example.tk/page")
        assert f.tld == ".tk"
        assert f.has_suspicious_tld is True


# ─────────────────────────────────────────────
#  RESULT STRUCTURE TESTS
# ─────────────────────────────────────────────

class TestResultStructure:

    def test_result_has_all_fields(self):
        result = detector.analyze_url("https://example.com")
        assert result.target is not None
        assert result.risk_score is not None
        assert result.risk_level in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
        assert result.confidence > 0
        assert result.sha256 is not None
        assert result.timestamp is not None
        assert isinstance(result.indicators, list)
        assert isinstance(result.features, dict)

    def test_sha256_consistency(self):
        r1 = detector.analyze_url("https://example.com")
        r2 = detector.analyze_url("https://example.com")
        assert r1.sha256 == r2.sha256

    def test_risk_score_bounds(self):
        urls = [
            "https://google.com",
            "http://192.168.1.1/paypal/login/verify/account/suspended",
            "http://bit.ly/abc",
            "https://secure-paypal.verify-now.tk/login?user=confirm&ref=email"
        ]
        for url in urls:
            result = detector.analyze_url(url)
            assert 0.0 <= result.risk_score <= 100.0
