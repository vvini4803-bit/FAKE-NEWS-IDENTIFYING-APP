from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Default Gemini API key (can be overridden by client)
DEFAULT_API_KEY = "AIzaSyCr78DNP49ogXs0Dic7qbA1s4v-wdv5Rw4"
genai.configure(api_key=DEFAULT_API_KEY)

# Comprehensive verified accounts database (2026)
# Structure: "platform:account" for unique keys across platforms
# Includes celebrities, politicians, news outlets, public figures
verified_accounts = {
    # ===== MAJOR NEWS NETWORKS =====
    "twitter:cnn": {"name": "cnn", "platform": "twitter", "type": "news_network", "followers": "60M+", "verified_tick": True},
    "twitter:bbcnews": {"name": "bbcnews", "platform": "twitter", "type": "news_network", "followers": "30M+", "verified_tick": True},
    "twitter:reuters": {"name": "reuters", "platform": "twitter", "type": "news_agency", "followers": "25M+", "verified_tick": True},
    "twitter:ap": {"name": "ap", "platform": "twitter", "type": "news_agency", "followers": "15M+", "verified_tick": True},
    "twitter:nytimes": {"name": "nytimes", "platform": "twitter", "type": "newspaper", "followers": "55M+", "verified_tick": True},
    "twitter:washingtonpost": {"name": "washingtonpost", "platform": "twitter", "type": "newspaper", "followers": "20M+", "verified_tick": True},
    "twitter:wsj": {"name": "wsj", "platform": "twitter", "type": "newspaper", "followers": "22M+", "verified_tick": True},
    "twitter:foxnews": {"name": "foxnews", "platform": "twitter", "type": "news_network", "followers": "22M+", "verified_tick": True},
    "twitter:nbcnews": {"name": "nbcnews", "platform": "twitter", "type": "news_network", "followers": "12M+", "verified_tick": True},
    "twitter:cbsnews": {"name": "cbsnews", "platform": "twitter", "type": "news_network", "followers": "8M+", "verified_tick": True},
    "twitter:abc": {"name": "abc", "platform": "twitter", "type": "news_network", "followers": "18M+", "verified_tick": True},

    # ===== POLITICIANS & WORLD LEADERS =====
    "twitter:potus": {"name": "potus", "platform": "twitter", "type": "government", "followers": "50M+", "verified_tick": True},
    "twitter:barackobama": {"name": "barackobama", "platform": "twitter", "type": "politician", "followers": "135M+", "verified_tick": True},
    "twitter:joebiden": {"name": "joebiden", "platform": "twitter", "type": "politician", "followers": "40M+", "verified_tick": True},
    "twitter:realdonaldtrump": {"name": "realdonaldtrump", "platform": "twitter", "type": "politician", "followers": "88M+", "verified_tick": True},
    "twitter:kanyewest": {"name": "kanyewest", "platform": "twitter", "type": "politician", "followers": "35M+", "verified_tick": True},
    "twitter:elonmusk": {"name": "elonmusk", "platform": "twitter", "type": "tech_entrepreneur", "followers": "225M+", "verified_tick": True},
    "twitter:nasa": {"name": "nasa", "platform": "twitter", "type": "government", "followers": "35M+", "verified_tick": True},
    "twitter:who": {"name": "who", "platform": "twitter", "type": "international_org", "followers": "12M+", "verified_tick": True},
    "twitter:un": {"name": "un", "platform": "twitter", "type": "international_org", "followers": "8M+", "verified_tick": True},

    # ===== CELEBRITIES - ACTORS =====
    "twitter:tomcruise": {"name": "tomcruise", "platform": "twitter", "type": "celebrity_actor", "followers": "50M+", "verified_tick": True},
    "twitter:therock": {"name": "therock", "platform": "twitter", "type": "celebrity_actor", "followers": "390M+", "verified_tick": True},
    "twitter:katyperry": {"name": "katyperry", "platform": "twitter", "type": "celebrity_singer", "followers": "265M+", "verified_tick": True},
    "twitter:oprah": {"name": "oprah", "platform": "twitter", "type": "celebrity_host", "followers": "48M+", "verified_tick": True},
    "twitter:cristiano": {"name": "cristiano", "platform": "twitter", "type": "celebrity_athlete", "followers": "625M+", "verified_tick": True},
    "twitter:cristiano7": {"name": "cristiano7", "platform": "twitter", "type": "celebrity_athlete", "followers": "150M+", "verified_tick": True},
    "twitter:leomessi": {"name": "leomessi", "platform": "twitter", "type": "celebrity_athlete", "followers": "85M+", "verified_tick": True},
    "twitter:taylorswift13": {"name": "taylorswift13", "platform": "twitter", "type": "celebrity_singer", "followers": "220M+", "verified_tick": True},
    "twitter:justinbieber": {"name": "justinbieber", "platform": "twitter", "type": "celebrity_singer", "followers": "120M+", "verified_tick": True},
    "twitter:arianagrande": {"name": "arianagrande", "platform": "twitter", "type": "celebrity_singer", "followers": "100M+", "verified_tick": True},
    "twitter:beyonce": {"name": "beyonce", "platform": "twitter", "type": "celebrity_singer", "followers": "180M+", "verified_tick": True},
    "twitter:rihanna": {"name": "rihanna", "platform": "twitter", "type": "celebrity_singer", "followers": "120M+", "verified_tick": True},
    "twitter:ladygaga": {"name": "ladygaga", "platform": "twitter", "type": "celebrity_singer", "followers": "90M+", "verified_tick": True},
    "twitter:eminem": {"name": "eminem", "platform": "twitter", "type": "celebrity_singer", "followers": "25M+", "verified_tick": True},
    "twitter:drake": {"name": "drake", "platform": "twitter", "type": "celebrity_singer", "followers": "60M+", "verified_tick": True},
    "twitter:snoopdogg": {"name": "snoopdogg", "platform": "twitter", "type": "celebrity_singer", "followers": "68M+", "verified_tick": True},
    "twitter:tomhanks": {"name": "tomhanks", "platform": "twitter", "type": "celebrity_actor", "followers": "35M+", "verified_tick": True},
    "twitter:johntravolta": {"name": "johntravolta", "platform": "twitter", "type": "celebrity_actor", "followers": "23M+", "verified_tick": True},
    "twitter:nicolasage": {"name": "nicolasage", "platform": "twitter", "type": "celebrity_actor", "followers": "18M+", "verified_tick": True},
    "twitter:whoopigoldberg": {"name": "whoopigoldberg", "platform": "twitter", "type": "celebrity_actor", "followers": "12M+", "verified_tick": True},
    "twitter:denzelwashington": {"name": "denzelwashington", "platform": "twitter", "type": "celebrity_actor", "followers": "28M+", "verified_tick": True},
    "twitter:merylstreep": {"name": "merylstreep", "platform": "twitter", "type": "celebrity_actor", "followers": "15M+", "verified_tick": True},
    "twitter:iamjackblack": {"name": "iamjackblack", "platform": "twitter", "type": "celebrity_actor", "followers": "25M+", "verified_tick": True},
    "twitter:jimcarrey": {"name": "jimcarrey", "platform": "twitter", "type": "celebrity_actor", "followers": "20M+", "verified_tick": True},
    "twitter:stevecarell": {"name": "stevecarell", "platform": "twitter", "type": "celebrity_actor", "followers": "8M+", "verified_tick": True},
    "twitter:tildawinton": {"name": "tildawinton", "platform": "twitter", "type": "celebrity_actor", "followers": "5M+", "verified_tick": True},

    # ===== ATHLETES =====
    "twitter:lebronjaes": {"name": "lebronjaes", "platform": "twitter", "type": "athlete", "followers": "165M+", "verified_tick": True},
    "twitter:kevindurant": {"name": "kevindurant", "platform": "twitter", "type": "athlete", "followers": "55M+", "verified_tick": True},
    "twitter:stephencurry30": {"name": "stephencurry30", "platform": "twitter", "type": "athlete", "followers": "45M+", "verified_tick": True},
    "twitter:rogerfederer": {"name": "rogerfederer", "platform": "twitter", "type": "athlete", "followers": "22M+", "verified_tick": True},
    "twitter:serenawilliams": {"name": "serenawilliams", "platform": "twitter", "type": "athlete", "followers": "25M+", "verified_tick": True},
    "twitter:usainjolt": {"name": "usainjolt", "platform": "twitter", "type": "athlete", "followers": "50M+", "verified_tick": True},
    "twitter:milesrainard": {"name": "milesrainard", "platform": "twitter", "type": "athlete", "followers": "5M+", "verified_tick": True},
    "twitter:tombrady": {"name": "tombrady", "platform": "twitter", "type": "athlete", "followers": "30M+", "verified_tick": True},

    # ===== TECH LEADERS =====
    "twitter:billgates": {"name": "billgates", "platform": "twitter", "type": "tech_leader", "followers": "65M+", "verified_tick": True},
    "twitter:timcook": {"name": "timcook", "platform": "twitter", "type": "tech_leader", "followers": "30M+", "verified_tick": True},
    "twitter:satyanadella": {"name": "satyanadella", "platform": "twitter", "type": "tech_leader", "followers": "15M+", "verified_tick": True},
    "twitter:sundarpichai": {"name": "sundarpichai", "platform": "twitter", "type": "tech_leader", "followers": "8M+", "verified_tick": True},
    "twitter:zuck": {"name": "zuck", "platform": "twitter", "type": "tech_leader", "followers": "30M+", "verified_tick": True},

    # ===== GOVERNMENT AGENCIES =====
    "twitter:fbi": {"name": "fbi", "platform": "twitter", "type": "government", "followers": "12M+", "verified_tick": True},
    "twitter:cdc": {"name": "cdc", "platform": "twitter", "type": "government", "followers": "3M+", "verified_tick": True},
    "twitter:usgs": {"name": "usgs", "platform": "twitter", "type": "government", "followers": "2M+", "verified_tick": True},
    "twitter:whitehouse": {"name": "whitehouse", "platform": "twitter", "type": "government", "followers": "40M+", "verified_tick": True},

    # ===== INSTAGRAM CELEBRITY ACCOUNTS =====
    "instagram:cristiano": {"name": "cristiano", "platform": "instagram", "type": "celebrity_athlete", "followers": "630M+", "verified_tick": True},
    "instagram:arianagrande": {"name": "arianagrande", "platform": "instagram", "type": "celebrity_singer", "followers": "380M+", "verified_tick": True},
    "instagram:taylorswift": {"name": "taylorswift", "platform": "instagram", "type": "celebrity_singer", "followers": "290M+", "verified_tick": True},
    "instagram:therock": {"name": "therock", "platform": "instagram", "type": "celebrity_actor", "followers": "390M+", "verified_tick": True},
    "instagram:justinbieber": {"name": "justinbieber", "platform": "instagram", "type": "celebrity_singer", "followers": "310M+", "verified_tick": True},
    "instagram:leomessi": {"name": "leomessi", "platform": "instagram", "type": "celebrity_athlete", "followers": "290M+", "verified_tick": True},
    "instagram:beyonce": {"name": "beyonce", "platform": "instagram", "type": "celebrity_singer", "followers": "320M+", "verified_tick": True},
    "instagram:rihanna": {"name": "rihanna", "platform": "instagram", "type": "celebrity_singer", "followers": "250M+", "verified_tick": True},
    "instagram:katyperry": {"name": "katyperry", "platform": "instagram", "type": "celebrity_singer", "followers": "200M+", "verified_tick": True},
    "instagram:dwayne": {"name": "dwayne", "platform": "instagram", "type": "celebrity_actor", "followers": "360M+", "verified_tick": True},
    "instagram:nasa": {"name": "nasa", "platform": "instagram", "type": "government", "followers": "90M+", "verified_tick": True},
    "instagram:elonmusk": {"name": "elonmusk", "platform": "instagram", "type": "tech_entrepreneur", "followers": "25M+", "verified_tick": True},
    "instagram:billgates": {"name": "billgates", "platform": "instagram", "type": "tech_leader", "followers": "20M+", "verified_tick": True},
    "instagram:oprah": {"name": "oprah", "platform": "instagram", "type": "celebrity_host", "followers": "35M+", "verified_tick": True},
    "instagram:cnn": {"name": "cnn", "platform": "instagram", "type": "news_network", "followers": "40M+", "verified_tick": True},
    "instagram:bbcnews": {"name": "bbcnews", "platform": "instagram", "type": "news_network", "followers": "25M+", "verified_tick": True},
    "instagram:nationalgeographic": {"name": "nationalgeographic", "platform": "instagram", "type": "media", "followers": "200M+", "verified_tick": True},

    # ===== FACEBOOK PAGES =====
    "facebook:cnn": {"name": "cnn", "platform": "facebook", "type": "news_network", "followers": "30M+", "verified_tick": True},
    "facebook:bbcnews": {"name": "bbcnews", "platform": "facebook", "type": "news_network", "followers": "20M+", "verified_tick": True},
    "facebook:nasa": {"name": "nasa", "platform": "facebook", "type": "government", "followers": "25M+", "verified_tick": True},
    "facebook:nytimes": {"name": "nytimes", "platform": "facebook", "type": "newspaper", "followers": "45M+", "verified_tick": True},
    "facebook:reuters": {"name": "reuters", "platform": "facebook", "type": "news_agency", "followers": "18M+", "verified_tick": True},
    "facebook:barackobama": {"name": "barackobama", "platform": "facebook", "type": "politician", "followers": "95M+", "verified_tick": True},
    "facebook:therock": {"name": "therock", "platform": "facebook", "type": "celebrity_actor", "followers": "300M+", "verified_tick": True},
    "facebook:beyonce": {"name": "beyonce", "platform": "facebook", "type": "celebrity_singer", "followers": "280M+", "verified_tick": True},
}

def analyze_news(text, account_info=None, api_key=None):
    """Advanced AI-powered news verification using Gemini - IMPROVED"""

    try:
        # Use custom API key if provided
        if api_key:
            genai.configure(api_key=api_key)
        
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        # IMPROVED prompt for accurate news detection with real AI analysis
        prompt = f"""You are TruthShield AI - an expert fact-checking and misinformation detection system with access to real-time fact databases.

=== ACCOUNT VERIFICATION ===
{account_info or "Unknown/Unverified Account"}

=== CONTENT TO ANALYZE ===
"{text}"

=== ANALYSIS FRAMEWORK ===
Use these criteria to determine if the news is REAL or FAKE:

1. FACT-CHECK AGAINST KNOWN EVENTS:
   - Is this supported by multiple credible news sources?
   - Does it match "official" statements from organizations/governments?
   - Can you find ANY contradicting evidence from reputable sources?

2. DETECT COMMON MISINFORMATION PATTERNS:
   - Sensationalized language ("SHOCKING!", "YOU WON'T BELIEVE")
   - Emotional manipulation (extreme fear/anger/outrage)
   - Lack of verifiable sources or citations
   - Vague claims ("Experts say..." without naming them)
   - Cherry-picked facts out of context
   - AI-generated or heavily edited media markers

3. SOURCE CREDIBILITY:
   - Is this posted by a VERIFIED account from a known credible source?
   - Major verified accounts: @cnn, @bbcnews, @reuters, @ap, @nytimes, @nasa, @who, @un
   - Unverified or low-credibility sources need MUCH stronger evidence

4. COMMON CONSPIRACY RED FLAGS:
   - Hidden truths known only to few
   - "They don't want you to know..."
   - Blames single entity for complex problems
   - Unfalsifiable claims
   - Attacks credibility rather than addressing facts

=== VERDICT RULES ===
REAL = Factually accurate, supported by evidence, from credible sources
FAKE = Provably false, contradicts established facts, misinformation
SUSPICIOUS = Partially true but misleading, lacking verification, needs investigation
SATIRE = Obvious parody/joke content
UNVERIFIABLE = Cannot determine with current information

=== INSTRUCTIONS ===
- Be STRICT about detecting misinformation
- Do NOT give unverified claims the benefit of doubt
- Verified sources get credibility boost ONLY if content is actually factual
- Look for manipulation tactics
- If unsure, mark as SUSPICIOUS not REAL

RESPOND WITH EXACTLY THIS FORMAT:
**VERDICT:** [REAL/FAKE/SUSPICIOUS/SATIRE/UNVERIFIABLE]
**CONFIDENCE:** X/10 (with specific reason)
**RISK LEVEL:** [LOW/MEDIUM/HIGH/CRITICAL]
**ANALYSIS:** 3-4 short sentences explaining your verdict
**KEY FINDINGS:**
- Finding 1
- Finding 2  
- Finding 3"""
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        error_msg = str(e)
        if "quota" in error_msg.lower() or "429" in error_msg:
            return f"QUOTA_ERROR: {error_msg}"
        return f"Analysis Error: {error_msg}"


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "TruthShield AI",
        "version": "2.0",
        "timestamp": datetime.now().isoformat()
    })

@app.route("/detect", methods=["POST"])
def detect():
    """Advanced news detection endpoint"""

    try:
        data = request.json
        text = data.get("text", "").strip()
        account = data.get("account", "").lower().strip()
        platform = data.get("platform", "twitter")  # twitter, instagram, facebook
        custom_api_key = data.get("api_key", "").strip() or None  # Get custom API key from request

        if not text:
            return jsonify({
                "error": "No news text provided",
                "status": "error"
            }), 400

        # Check account verification
        account_key = f"{platform}:{account}"
        account_info = verified_accounts.get(account_key, {})

        is_verified = bool(account_info)
        account_details = {
            "name": account,
            "platform": platform,
            "verified": is_verified,
            "type": account_info.get("type", "unknown"),
            "followers": account_info.get("followers", "unknown")
        } if is_verified else {
            "name": account,
            "platform": platform,
            "verified": False,
            "type": "unverified",
            "followers": "unknown",
            "warning": "This account is not in our verified database"
        }

        # Enhanced account context for AI analysis
        account_context = f"Account: {account} | Platform: {platform} | Verified: {is_verified} | Type: {account_details['type']} | Followers: {account_details['followers']}"

        # Single AI analysis call (optimized for rate limits)
        analysis_result = analyze_news(text, account_context, api_key=custom_api_key)

        # Determine risk level from analysis
        risk_level = "LOW"
        if "CRITICAL" in analysis_result.upper():
            risk_level = "CRITICAL"
        elif "HIGH" in analysis_result.upper():
            risk_level = "HIGH"
        elif "MEDIUM" in analysis_result.upper():
            risk_level = "MEDIUM"

        return jsonify({
            "status": "success",
            "timestamp": datetime.now().isoformat(),
            "account": account_details,
            "content": {
                "text": text,
                "length": len(text),
                "platform": platform
            },
            "analysis": {
                "result": analysis_result,
                "risk_level": risk_level,
                "ai_model": "gemini-2.5-flash"
            },
            "metadata": {
                "processed_by": "TruthShield AI v2.0",
                "api_version": "2026.1",
                "processing_time": "real-time"
            }
        })

    except Exception as e:
        return jsonify({
            "error": f"Server error: {str(e)}",
            "status": "error"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)