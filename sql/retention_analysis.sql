-- Overall Customer Churn KPI

SELECT
    COUNT(*) AS total_customers,

    SUM(Churned) AS churned_customers,

    ROUND(
        (SUM(Churned) / COUNT(*)) * 100,
        2
    ) AS churn_rate_percentage

FROM cleaned_ecommerce_customer_churn;

-- Insight:
-- The dataset contains 50,000 customers.
-- 14,450 customers are classified as churned,
-- resulting in an overall churn rate of 28.90%.
--
-- This provides the baseline retention KPI for the SQL analysis.

-- ============================================
-- Hypothesis 1: Engagement Behavior
-- ============================================
-- Business Question:
-- How do engagement metrics differ between churned and retained customers?
--
-- Hypothesis:
-- Churned customers are expected to show lower engagement behavior
-- than retained customers across metrics such as login frequency,
-- session duration, and pages per session.
--
-- Purpose:
-- This query compares average engagement metrics between retained
-- and churned customers to validate whether churn is associated
-- with lower customer activity.
-- ============================================

SELECT

    Churned,

    ROUND(AVG(Login_Frequency), 2) AS avg_login_frequency,

    ROUND(AVG(Session_Duration_Avg), 2) AS avg_session_duration,

    ROUND(AVG(Pages_Per_Session), 2) AS avg_pages_per_session,

    ROUND(AVG(Cart_Abandonment_Rate), 2) AS avg_cart_abandonment_rate

FROM cleaned_ecommerce_customer_churn

GROUP BY Churned;

-- Insight:
-- Churned customers show lower average login frequency,
-- shorter average session duration, and fewer pages per session.
-- They also show a higher average cart abandonment rate.
--
-- This supports the hypothesis that lower engagement behavior
-- is associated with churn and may serve as an early warning signal
-- for retention risk.
--
-- Important:
-- These results show association, not causation.

-- ============================================
-- Hypothesis 2: Inactivity & Cart Abandonment
-- ============================================
-- Business Question:
-- Do customers with lower activity and higher cart abandonment
-- behavior show increased churn risk?
--
-- Hypothesis:
-- Customers with lower login frequency and higher cart abandonment
-- rates are more likely to churn.
--
-- Purpose:
-- This analysis creates behavioral customer segments based on
-- engagement and cart abandonment behavior to identify
-- high-risk churn groups.
-- ============================================

SELECT

    CASE
        WHEN Login_Frequency < 10
             AND Cart_Abandonment_Rate > 60
        THEN 'High Risk'

        WHEN Login_Frequency >= 10
             AND Cart_Abandonment_Rate <= 60
        THEN 'Low Risk'

        ELSE 'Medium Risk'
    END AS customer_risk_segment,

    COUNT(*) AS total_customers,

    SUM(Churned) AS churned_customers,

    ROUND(
        (SUM(Churned) / COUNT(*)) * 100,
        2
    ) AS churn_rate_percentage

FROM cleaned_ecommerce_customer_churn

GROUP BY customer_risk_segment

ORDER BY churn_rate_percentage DESC;

-- Insight:
-- Customers classified as "High Risk" show a substantially
-- higher churn rate (47.08%) compared to low-risk customers (19.42%).
--
-- This suggests that lower engagement behavior combined with
-- elevated cart abandonment may serve as a strong indicator
-- of future churn risk.
--
-- The segmentation logic appears effective in distinguishing
-- customer retention behavior across risk groups.
--
-- Potential business actions:
-- - targeted retention campaigns
-- - abandoned cart interventions
-- - personalized engagement reminders
-- - loyalty incentives for at-risk users

-- ============================================
-- Hypothesis 3: Purchasing Behavior & Customer Value
-- ============================================
-- Business Question:
-- Do retained customers generate stronger long-term
-- purchasing behavior than churned customers?
--
-- Hypothesis:
-- Retained customers are expected to show higher
-- purchasing activity and customer value metrics.
--
-- Purpose:
-- This analysis compares customer purchasing behavior
-- between churned and retained users to evaluate
-- whether stronger commercial engagement is associated
-- with customer retention.
-- ============================================

SELECT

    Churned,

    ROUND(AVG(Total_Purchases), 2) AS avg_total_purchases,

    ROUND(AVG(Average_Order_Value), 2) AS avg_order_value,

    ROUND(AVG(Lifetime_Value), 2) AS avg_lifetime_value,

    ROUND(AVG(Discount_Usage_Rate), 2) AS avg_discount_usage_rate

FROM cleaned_ecommerce_customer_churn

GROUP BY Churned;

-- Insight:
-- Retained customers show higher average purchasing frequency
-- and slightly higher lifetime value compared to churned customers.
--
-- However, churned customers display a higher average order value,
-- suggesting that some churned users may purchase less frequently
-- but place larger individual orders.
--
-- This indicates that retention behavior may be more strongly linked
-- to engagement consistency and purchasing frequency than to
-- single transaction size alone.
--
-- The hypothesis is partially supported.

-- ==================================================
-- Hypothesis 4:
-- Demographic vs Behavioral Influence on Churn
-- ==================================================

-- Purpose:
-- This analysis evaluates whether membership duration
-- meaningfully differentiates churn behavior.

SELECT

    CASE

        WHEN Membership_Years < 2 THEN 'New Customers'

        WHEN Membership_Years < 4 THEN 'Mid-Term Customers'

        ELSE 'Long-Term Customers'

    END AS membership_segment,

    COUNT(*) AS total_customers,

    SUM(Churned) AS churned_customers,

    ROUND(
        (SUM(Churned) / COUNT(*)) * 100,
        2
    ) AS churn_rate_percentage

FROM cleaned_ecommerce_customer_churn

GROUP BY membership_segment

ORDER BY churn_rate_percentage DESC;

-- Insight:
-- Membership duration shows only minimal differences
-- in churn behavior across customer groups.
--
-- This suggests that behavioral engagement metrics
-- such as login frequency, session duration, and
-- cart abandonment are stronger churn indicators
-- than membership duration alone.

-- ==================================================
-- Window Function:
-- Customer Lifetime Value Ranking
-- ==================================================

-- Purpose:
-- This analysis ranks customers based on
-- lifetime value within churn groups.

SELECT

    Churned,

    Lifetime_Value,

    Total_Purchases,

    RANK() OVER (
        PARTITION BY Churned
        ORDER BY Lifetime_Value DESC
    ) AS lifetime_value_rank

FROM cleaned_ecommerce_customer_churn

LIMIT 20;

-- Insight:
-- The highest customer lifetime values are primarily
-- concentrated among retained customers.
--
-- This suggests that long-term customer retention
-- is strongly associated with higher cumulative
-- purchasing behavior and customer value generation.
--
-- The ranking analysis also demonstrates how
-- window functions can be used to identify
-- top-performing customer segments within groups.