import os
from app import create_app, db
from app.models.user import User
from app.models.instructor import Instructor
from app.models.yoga_class import YogaClass
from app.models.subscription import SubscriptionPlan

app = create_app(os.environ.get('FLASK_ENV', 'default'))


def seed_database():
    """Populate the database with sample data."""
    if SubscriptionPlan.query.first():
        return  # Already seeded

    # Subscription Plans
    plans = [
        SubscriptionPlan(
            name='Weekly', duration_days=7, price=19.99,
            original_price=19.99, discount_percent=0,
            description='Perfect for trying out our studio.',
            features='["Access to all classes","Morning & Evening sessions","Cancel anytime","Email support"]',
            is_popular=False
        ),
        SubscriptionPlan(
            name='Monthly', duration_days=30, price=59.99,
            original_price=79.96, discount_percent=25,
            description='Our most flexible plan for regular practitioners.',
            features='["Access to all classes","Morning & Evening sessions","Unlimited class booking","Priority support","Progress tracking"]',
            is_popular=True
        ),
        SubscriptionPlan(
            name='Quarterly', duration_days=90, price=149.99,
            original_price=179.97, discount_percent=17,
            description='Commit to your practice and save.',
            features='["Access to all classes","Morning & Evening sessions","Unlimited class booking","Priority support","Progress tracking","Nutrition guide PDF","1 free private session"]',
            is_popular=False
        ),
        SubscriptionPlan(
            name='Yearly', duration_days=365, price=499.99,
            original_price=719.88, discount_percent=31,
            description='Best value for dedicated yogis.',
            features='["Access to all classes","Morning & Evening sessions","Unlimited class booking","24/7 premium support","Progress tracking","Nutrition guide PDF","4 free private sessions","Guest passes (2/month)","Exclusive workshops"]',
            is_popular=False
        ),
    ]
    db.session.add_all(plans)

    # Instructors
    instructors_data = [
        Instructor(
            name='Priya Sharma',
            bio='Priya has been practicing yoga for over 15 years and teaching for 10. Certified in Hatha and Vinyasa, she brings a gentle yet powerful approach to every class.',
            specialization='Hatha, Vinyasa',
            rating=4.9, experience_years=10,
            certifications='RYT-500, Yin Yoga Certified',
            image_url='https://images.unsplash.com/photo-1518611012118-696072aa579a?w=400&h=400&fit=crop'
        ),
        Instructor(
            name='Arjun Mehta',
            bio='Arjun discovered yoga during his recovery from a sports injury and never looked back. He specializes in Power Yoga and Ashtanga, helping students build strength and flexibility.',
            specialization='Power Yoga, Ashtanga',
            rating=4.8, experience_years=8,
            certifications='RYT-200, Ashtanga Primary Series',
            image_url='https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=400&h=400&fit=crop'
        ),
        Instructor(
            name='Sarah Chen',
            bio='Sarah trained in India for 3 years before bringing her knowledge back home. Her Yin and Restorative classes are beloved for their calming, healing energy.',
            specialization='Yin Yoga, Restorative',
            rating=5.0, experience_years=12,
            certifications='RYT-500, Yin Yoga Advanced, Meditation Teacher',
            image_url='https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=400&fit=crop'
        ),
        Instructor(
            name='Raj Patel',
            bio='Raj combines traditional Kundalini practices with modern mindfulness techniques. His morning sessions are legendary for setting the perfect tone for the day.',
            specialization='Kundalini, Meditation',
            rating=4.7, experience_years=6,
            certifications='KRI Level 1 & 2, Mindfulness Coach',
            image_url='https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400&h=400&fit=crop'
        ),
    ]
    db.session.add_all(instructors_data)
    db.session.flush()

    # Yoga Classes
    p, a, s, r = instructors_data[0], instructors_data[1], instructors_data[2], instructors_data[3]

    classes_data = [
        YogaClass(title='Sunrise Hatha Flow', class_type='Hatha', instructor=p,
                  time_of_day='morning', start_time='06:00 AM', duration=60,
                  capacity=20, difficulty='Beginner', day_of_week='Daily',
                  description='Start your day with this gentle Hatha flow designed to awaken the body and calm the mind.',
                  image_url='https://images.unsplash.com/photo-1599447421416-3414500d18a5?w=800&fit=crop'),
        YogaClass(title='Power Vinyasa', class_type='Vinyasa', instructor=p,
                  time_of_day='morning', start_time='07:30 AM', duration=75,
                  capacity=15, difficulty='Intermediate', day_of_week='Daily',
                  description='Dynamic sequences that build heat, strength and endurance.',
                  image_url='https://images.unsplash.com/photo-1588286840104-8957b019727f?w=800&fit=crop'),
        YogaClass(title='Ashtanga Primary Series', class_type='Ashtanga', instructor=a,
                  time_of_day='morning', start_time='08:00 AM', duration=90,
                  capacity=12, difficulty='Advanced', day_of_week='Daily',
                  description='The traditional Mysore-style Ashtanga practice following the primary series.',
                  image_url='https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=800&fit=crop'),
        YogaClass(title='Kundalini Awakening', class_type='Kundalini', instructor=r,
                  time_of_day='morning', start_time='06:30 AM', duration=60,
                  capacity=18, difficulty='Beginner', day_of_week='Daily',
                  description='Ancient kriyas and meditations to raise your energy and awareness.',
                  image_url='https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&fit=crop'),
        YogaClass(title='Evening Yin Yoga', class_type='Yin', instructor=s,
                  time_of_day='evening', start_time='06:00 PM', duration=75,
                  capacity=20, difficulty='Beginner', day_of_week='Daily',
                  description='Deep, passive stretches held for 3-5 minutes to target connective tissues.',
                  image_url='https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800&fit=crop'),
        YogaClass(title='Restorative Deep Rest', class_type='Restorative', instructor=s,
                  time_of_day='evening', start_time='07:30 PM', duration=60,
                  capacity=16, difficulty='Beginner', day_of_week='Daily',
                  description='A deeply nourishing practice using props to fully support your body.',
                  image_url='https://images.unsplash.com/photo-1545205597-3d9d02c29597?w=800&fit=crop'),
        YogaClass(title='Power Evening Flow', class_type='Power', instructor=a,
                  time_of_day='evening', start_time='05:30 PM', duration=60,
                  capacity=15, difficulty='Intermediate', day_of_week='Daily',
                  description='Release the stress of the day with this energizing power flow.',
                  image_url='https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=800&fit=crop'),
        YogaClass(title='Meditation & Pranayama', class_type='Kundalini', instructor=r,
                  time_of_day='evening', start_time='08:00 PM', duration=45,
                  capacity=25, difficulty='Beginner', day_of_week='Daily',
                  description='End your day with breathwork and meditation for deep peace and clarity.',
                  image_url='https://images.unsplash.com/photo-1593811167562-9cef47bfc4d7?w=800&fit=crop'),
        YogaClass(title='Weekend Hatha Basics', class_type='Hatha', instructor=p,
                  time_of_day='morning', start_time='09:00 AM', duration=60,
                  capacity=25, difficulty='Beginner', day_of_week='Saturday',
                  description='Perfect introduction to yoga for complete beginners.',
                  image_url='https://images.unsplash.com/photo-1599447421416-3414500d18a5?w=800&fit=crop'),
        YogaClass(title='Sunday Slow Flow', class_type='Vinyasa', instructor=p,
                  time_of_day='morning', start_time='10:00 AM', duration=90,
                  capacity=20, difficulty='Beginner', day_of_week='Sunday',
                  description='A slow, mindful Vinyasa class perfect for your Sunday reset.',
                  image_url='https://images.unsplash.com/photo-1588286840104-8957b019727f?w=800&fit=crop'),
    ]
    db.session.add_all(classes_data)
    db.session.commit()
    print('[SEED] Database seeded successfully.')


with app.app_context():
    db.create_all()
    seed_database()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
