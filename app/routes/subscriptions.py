from flask import Blueprint, render_template, jsonify
from app.models.subscription import SubscriptionPlan

subscriptions_bp = Blueprint('subscriptions', __name__)


@subscriptions_bp.route('/subscriptions')
def list_subscriptions():
    plans = SubscriptionPlan.query.filter_by(is_active=True).order_by(SubscriptionPlan.duration_days).all()
    return render_template('subscriptions/list.html', plans=plans)


@subscriptions_bp.route('/subscriptions/<int:plan_id>')
def subscription_detail(plan_id):
    plan = SubscriptionPlan.query.get_or_404(plan_id)
    return jsonify({
        'id': plan.id, 'name': plan.name, 'duration_days': plan.duration_days,
        'price': plan.price, 'original_price': plan.original_price,
        'discount_percent': plan.discount_percent, 'description': plan.description,
        'features': plan.features, 'is_popular': plan.is_popular
    })
