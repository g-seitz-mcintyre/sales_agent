from typing import List, Literal, Optional

from pydantic import BaseModel, Field

# ---------------------------------------------------------------------------
# Base model
# ---------------------------------------------------------------------------


class SwarmBaseModel(BaseModel):
    """Base model for agent inputs/outputs in the swarm."""

    class Config:
        extra = "ignore"  # ignore unexpected fields from the LLM


# ---------------------------------------------------------------------------
# 1) Research Agent output models
# ---------------------------------------------------------------------------


class AccountOverview(SwarmBaseModel):
    """Summary information about the target account/company."""

    name: Optional[str] = Field(
        default=None, description="Official name of the account/company."
    )
    website: Optional[str] = Field(
        default=None, description="Primary website URL of the company."
    )
    industry: Optional[str] = Field(
        default=None, description="Industry or vertical the company operates in."
    )
    hq_location: Optional[str] = Field(
        default=None,
        description="Headquarters location (city, country) of the company.",
    )
    company_size: Optional[str] = Field(
        default=None,
        description="Approximate size of the company, e.g., '11-50', '201-500'.",
    )
    one_line_description: Optional[str] = Field(
        default=None,
        description="Short, plain-language description of what the company does.",
    )
    key_products_or_services: List[str] = Field(
        default_factory=list, description="Key products or services the company offers."
    )
    target_customers: Optional[str] = Field(
        default=None,
        description="Summary of the main customer segments or personas the company serves.",
    )


class AccountTrigger(SwarmBaseModel):
    """Event or change related to the account that can be used as an outreach trigger."""

    type: Literal[
        "funding",
        "hiring",
        "product_launch",
        "expansion",
        "cost_cutting",
        "leadership_change",
        "partnership",
        "other",
    ] = Field(description="Category of trigger event relevant for outreach.")
    description: Optional[str] = Field(
        default=None, description="Short description of the trigger event."
    )
    why_it_matters_for_outreach: Optional[str] = Field(
        default=None,
        description="Explanation of why this trigger is relevant for outreach.",
    )
    approx_date: Optional[str] = Field(
        default=None,
        description="Approximate date of the trigger in 'YYYY-MM' or 'YYYY-MM-DD' format.",
    )
    recency: Optional[str] = Field(
        default=None, description="The recency of the trigger event."
    )
    source: Optional[str] = Field(
        default=None, description="Short label referencing the source of this trigger."
    )


class AccountTechStack(SwarmBaseModel):
    """Overview of the company's technology stack relevant to sales."""

    crm: List[str] = Field(
        default_factory=list,
        description="Customer relationship management tools in use.",
    )
    marketing_automation: List[str] = Field(
        default_factory=list, description="Marketing automation platforms in use."
    )
    sales_engagement: List[str] = Field(
        default_factory=list, description="Sales engagement or sequencing tools in use."
    )
    analytics_and_data: List[str] = Field(
        default_factory=list,
        description="Analytics, BI, and data-related tools in use.",
    )
    support_and_success: List[str] = Field(
        default_factory=list,
        description="Support, helpdesk, or customer success tools in use.",
    )
    infrastructure_and_hosting: List[str] = Field(
        default_factory=list,
        description="Infrastructure, hosting, or cloud providers in use.",
    )
    commerce_and_billing: List[str] = Field(
        default_factory=list,
        description="Commerce, billing, or payment systems in use.",
    )
    other_relevant_tech: List[str] = Field(
        default_factory=list,
        description="Any other technologies relevant to our product or outreach.",
    )
    fit_commentary: Optional[str] = Field(
        default=None,
        description="Short assessment of how this stack relates to our product.",
    )


class DealSummary(SwarmBaseModel):
    """Summary of a deal associated with the account in HubSpot."""

    name: Optional[str] = Field(default=None, description="Name of the deal.")
    stage: Optional[str] = Field(default=None, description="Current stage of the deal.")
    amount: Optional[float] = Field(
        default=None, description="Deal amount in the relevant currency, if known."
    )
    close_date: Optional[str] = Field(
        default=None,
        description="Expected or actual close date in 'YYYY-MM-DD' format, if known.",
    )


class HubSpotCompanySummary(SwarmBaseModel):
    """Key HubSpot CRM information about the company/account."""

    lifecycle_stage: Optional[str] = Field(
        default=None, description="HubSpot lifecycle stage of the company."
    )
    lead_status: Optional[str] = Field(
        default=None, description="Lead status field for the company in HubSpot."
    )
    owner: Optional[str] = Field(
        default=None,
        description="Name or identifier of the HubSpot owner of this company.",
    )
    open_deals: List[DealSummary] = Field(
        default_factory=list,
        description="List of open deals associated with this company.",
    )
    recent_activity_notes: Optional[str] = Field(
        default=None,
        description="Short summary of recent meaningful company activity in HubSpot.",
    )


class HubSpotContactSummary(SwarmBaseModel):
    """Key HubSpot CRM information about the contact/lead."""

    lifecycle_stage: Optional[str] = Field(
        default=None, description="HubSpot lifecycle stage of the contact."
    )
    lead_status: Optional[str] = Field(
        default=None, description="Lead status field for the contact in HubSpot."
    )
    owner: Optional[str] = Field(
        default=None,
        description="Name or identifier of the HubSpot owner of this contact.",
    )
    last_activity_date: Optional[str] = Field(
        default=None,
        description="Date of last logged activity with the contact in 'YYYY-MM-DD' format, if known.",
    )
    recent_engagement_summary: Optional[str] = Field(
        default=None,
        description="Short summary of recent engagement such as emails, calls, meetings, or form fills.",
    )


class HubSpotSummary(SwarmBaseModel):
    """Aggregated HubSpot information for the account and contact."""

    company: HubSpotCompanySummary = Field(
        description="Summary of the company's HubSpot CRM data."
    )
    contact: HubSpotContactSummary = Field(
        description="Summary of the contact's HubSpot CRM data."
    )


class ContactOverview(SwarmBaseModel):
    """Overview of the target contact's professional profile."""

    full_name: Optional[str] = Field(
        default=None, description="Full name of the contact."
    )
    title: Optional[str] = Field(
        default=None, description="Current job title of the contact."
    )
    seniority: Optional[str] = Field(
        default=None,
        description="Seniority level (e.g., IC, Manager, Director, VP, C-level).",
    )
    department: Optional[str] = Field(
        default=None,
        description="Department or function the contact belongs to (e.g., Sales, Marketing).",
    )
    location: Optional[str] = Field(
        default=None,
        description="Location of the contact, typically city and/or country.",
    )
    linkedin_url: Optional[str] = Field(
        default=None, description="URL to the contact's LinkedIn profile, if known."
    )
    role_summary: Optional[str] = Field(
        default=None,
        description="Short summary inferring the contact's responsibilities and KPIs.",
    )
    career_highlights: List[str] = Field(
        default_factory=list,
        description="Notable career roles or achievements relevant to outreach.",
    )


class ContactPersonalSignal(SwarmBaseModel):
    """Personal or public signals from the contact that can guide personalization."""

    type: Literal["post", "article", "talk", "interview", "side_project", "other"] = (
        Field(description="Type of public signal or content from the contact.")
    )
    description: Optional[str] = Field(
        default=None, description="Short description of the signal or content."
    )
    implied_priority_or_interest: Optional[str] = Field(
        default=None, description="What this signal suggests the contact cares about."
    )
    source: Optional[str] = Field(
        default=None,
        description="Short label or link referencing where the signal was observed.",
    )


class FitAssessment(SwarmBaseModel):
    """Assessment of ICP fit and intent/readiness for the account and contact."""

    icp_fit_score_1_to_5: Optional[int] = Field(
        default=None,
        description="Overall ICP fit score from 1 (low) to 5 (excellent).",
        ge=1,
        le=5,
    )
    intent_or_readiness_score_1_to_5: Optional[int] = Field(
        default=None,
        description="Estimated intent or readiness score from 1 (low) to 5 (high).",
        ge=1,
        le=5,
    )
    why_icp_fit: Optional[str] = Field(
        default=None,
        description="Reasoning for the ICP fit score in 2-4 bullets or short paragraphs.",
    )
    why_now: Optional[str] = Field(
        default=None,
        description="Reasoning why now is a good time to reach out, based on triggers.",
    )
    risks_or_red_flags: List[str] = Field(
        default_factory=list,
        description="Any potential issues or red flags that may hinder a deal.",
    )


class PersonalizationAssets(SwarmBaseModel):
    """Pre-baked personalization elements derived from the research."""

    icebreakers: List[str] = Field(
        default_factory=list,
        description="Short icebreaker lines for outbound messages.",
    )
    value_hypotheses: List[str] = Field(
        default_factory=list,
        description="Hypotheses linking the prospect's situation to our value.",
    )
    angle_ideas: List[str] = Field(
        default_factory=list,
        description="Ideas for positioning or messaging angles in outreach.",
    )


class ResearchSource(SwarmBaseModel):
    """Source reference used for the research."""

    label: Optional[str] = Field(
        default=None, description="Short human-readable label for the source."
    )
    url: Optional[str] = Field(
        default=None, description="URL to the source, if applicable."
    )
    type: Literal["account", "contact", "tech", "news", "hubspot", "other"] = Field(
        default="account", description="Category of the source."
    )


class ResearchAgentOutput(SwarmBaseModel):
    """Structured output produced by the Research Agent for a given account and contact."""

    account_overview: AccountOverview = Field(
        description="Summary information about the target account/company."
    )
    account_triggers: List[AccountTrigger] = Field(
        default_factory=list,
        description="List of trigger events associated with the account.",
    )
    account_tech_stack: AccountTechStack = Field(
        description="Overview of the account's relevant technology stack."
    )
    hubspot_summary: HubSpotSummary = Field(
        description="Aggregated HubSpot CRM summary for company and contact."
    )
    contact_overview: ContactOverview = Field(
        description="Overview of the target contact's professional profile."
    )
    contact_personal_signals: List[ContactPersonalSignal] = Field(
        default_factory=list, description="Personal/public signals for personalization."
    )
    fit_assessment: FitAssessment = Field(
        description="ICP fit and intent/readiness assessment for this account/contact."
    )
    personalization_assets: PersonalizationAssets = Field(
        description="Pre-baked personalization snippets derived from research."
    )
    sources: List[ResearchSource] = Field(
        default_factory=list, description="List of sources used in the research."
    )


# ---------------------------------------------------------------------------
# 2) Personalization Intelligence Agent output models
# ---------------------------------------------------------------------------


class PrimaryAngle(SwarmBaseModel):
    """Primary personalization/messaging angle selected for this prospect."""

    title: Optional[str] = Field(
        default=None, description="Short name or label for the primary angle."
    )
    reasoning: Optional[str] = Field(
        default=None,
        description="Short explanation of why this is the strongest angle.",
    )


class TriggerRelevance(SwarmBaseModel):
    """Explanation of how a specific trigger relates to outreach messaging."""

    trigger: str = Field(
        description="Name or label of the trigger (e.g. 'funding', 'hiring')."
    )
    why_it_matters: Optional[str] = Field(
        default=None, description="Why this trigger is important for outreach."
    )


class PersonaPriorityMap(SwarmBaseModel):
    """Expected KPIs, pain points, and messaging guidance for this persona."""

    role: Optional[str] = Field(
        default=None, description="Role or persona of the contact (e.g., VP Sales)."
    )
    likely_kpis: List[str] = Field(
        default_factory=list,
        description="List of KPIs this persona likely cares about.",
    )
    likely_pain_points: List[str] = Field(
        default_factory=list, description="List of likely pain points for this persona."
    )
    messaging_guidance: Optional[str] = Field(
        default=None, description="Guidance on how to frame messages for this persona."
    )


class TechStackInterpretation(SwarmBaseModel):
    """Interpretation of the account's tech stack in relation to our product."""

    opportunities: List[str] = Field(
        default_factory=list, description="Opportunities suggested by their tech stack."
    )
    risks: List[str] = Field(
        default_factory=list,
        description="Risks or blockers suggested by their tech stack.",
    )
    integration_or_replacement_angles: List[str] = Field(
        default_factory=list,
        description="Ideas for integrations or replacements involving our product.",
    )


class OutreachStrategyRecommendations(SwarmBaseModel):
    """Recommendations on outreach tone, channel, and sequence strategy."""

    tone: Optional[str] = Field(
        default=None, description="Recommended tone (e.g., 'concise and ROI-focused')."
    )
    channel_notes: Optional[str] = Field(
        default=None, description="Notes about which channels to favor or avoid."
    )
    sequence_hint: Optional[str] = Field(
        default=None,
        description="High-level suggestion for structuring the outreach sequence.",
    )


class PersonalizationIntelligenceOutput(SwarmBaseModel):
    """Structured output of the Personalization Intelligence Agent."""

    primary_angle: PrimaryAngle = Field(
        description="Primary personalization/messaging angle for this prospect."
    )
    personalization_snippets: List[str] = Field(
        default_factory=list, description="Ready-to-use personalization snippets."
    )
    value_hypotheses: List[str] = Field(
        default_factory=list, description="Concise value hypotheses based on research."
    )
    trigger_relevance: List[TriggerRelevance] = Field(
        default_factory=list, description="List of triggers and why they matter."
    )
    persona_priority_map: PersonaPriorityMap = Field(
        description="Expected KPIs and pain points for the persona."
    )
    tech_stack_interpretation: TechStackInterpretation = Field(
        description="Interpretation of the account's tech stack."
    )
    account_level_angles: List[str] = Field(
        default_factory=list,
        description="Messaging angles tied to the company context.",
    )
    contact_level_angles: List[str] = Field(
        default_factory=list,
        description="Messaging angles tied to the contact's background and role.",
    )
    do_not_use: List[str] = Field(
        default_factory=list,
        description="Topics, angles, or details that should be avoided in outreach.",
    )
    outreach_strategy_recommendations: OutreachStrategyRecommendations = Field(
        description="Recommendations for tone, channel, and sequence design."
    )


# ---------------------------------------------------------------------------
# 3) Outreach Message Generator (4-email sequence) output models
# ---------------------------------------------------------------------------


class EmailStep(SwarmBaseModel):
    """One step in a multi-touch outreach email sequence."""

    step_number: int = Field(
        description="Position of this email within the sequence (e.g., 1–4)."
    )
    label: Optional[str] = Field(
        default=None,
        description="Human-readable label describing the purpose of this step.",
    )
    send_condition: Optional[str] = Field(
        default=None,
        description="Condition under which this email should be sent (e.g., 'no reply to previous').",
    )
    recommended_day_offset: Optional[int] = Field(
        default=None,
        description="Recommended number of days after the previous email to send this one.",
    )
    subject_line: Optional[str] = Field(
        default=None, description="Subject line of the email."
    )
    body: Optional[str] = Field(
        default=None,
        description="Full body content of the email, including line breaks.",
    )
    primary_angle_used: Optional[str] = Field(
        default=None,
        description="Description of which personalization angle is used in this step.",
    )
    cta: Optional[str] = Field(
        default=None, description="Primary call to action in this email."
    )


class OutreachSequenceReasoning(SwarmBaseModel):
    """Reasoning behind the structure and angles used in an outreach email sequence."""

    overall_strategy: Optional[str] = Field(
        default=None,
        description="High-level description of how the sequence works together.",
    )
    angles_used: List[str] = Field(
        default_factory=list,
        description="Descriptions of which angles were used across the sequence.",
    )
    rejected_angles: List[str] = Field(
        default_factory=list, description="Angles that were not used and why."
    )


class OutreachSequenceOutput(SwarmBaseModel):
    """Structured output of the Outreach Message Generator Agent for a 4-touch email sequence."""

    sequence_type: Literal["4-touch-email"] = Field(
        description="Type of sequence produced, fixed to '4-touch-email'."
    )
    recommended_cadence_days: List[int] = Field(
        default_factory=list,
        description="Recommended day offsets for each step in the sequence.",
    )
    emails: List[EmailStep] = Field(
        default_factory=list,
        description="List of email steps in the outreach sequence.",
    )
    alternative_openers: List[str] = Field(
        default_factory=list,
        description="Alternative intro lines for experimentation across the sequence.",
    )
    cta_options: List[str] = Field(
        default_factory=list,
        description="Alternative CTA phrases that match tone and channel.",
    )
    reasoning: OutreachSequenceReasoning = Field(
        description="Reasoning behind the chosen structure and angles."
    )


# ---------------------------------------------------------------------------
# 4) Localization Agent models
# ---------------------------------------------------------------------------


class LocalizedOutreachSequence(OutreachSequenceOutput):
    """Localized version of an outreach email sequence, same structure but translated text."""

    pass


class LanguageSpec(SwarmBaseModel):
    """Specification for how the Localization Agent should translate and adapt outreach content."""

    target_language: str = Field(
        description="Name of the target language (e.g., 'German', 'Spanish')."
    )
    locale: Optional[str] = Field(
        default=None,
        description="Optional locale code for the target language (e.g., 'de-DE').",
    )
    formality: Optional[Literal["formal", "neutral", "informal"]] = Field(
        default="formal", description="Desired level of formality for the translation."
    )


class LocalizationRequest(SwarmBaseModel):
    """Request combining an outreach message payload with a language specification for localization."""

    messages_payload: OutreachSequenceOutput = Field(
        description="Original outreach sequence to be localized."
    )
    language_spec: LanguageSpec = Field(
        description="Language and style instructions for localization."
    )
