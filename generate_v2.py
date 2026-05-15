import json

SYSTEM_PROMPT = "You are an expert QA assistant. For every Acceptance Criterion provided, you must generate exactly the required Positive, Negative, Edge test case in a structured JSON format. Atleast one Test case of each type should be present."

# Each website has epics -> features -> stories -> acceptance_criteria (with test cases)
# Structure: { website: [ { epic, features: [ { feature, stories: [ { story, acceptance_criteria: [ { ac, positive, negative, edge } ] } ] } ] } ] }

WEBSITES = {}

# ============================================================
# 1. SPOTIFY
# ============================================================
WEBSITES["Spotify"] = [
    {
        "epic": "Spotify Premium Subscription & Plans",
        "features": [
            {
                "feature": "Premium Plan Enrollment",
                "stories": [
                    {
                        "story": "Individual Plan Sign-Up",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a free-tier Spotify user, When they select the Individual Premium plan and enter valid payment details, Then the subscription is activated and the user gains access to ad-free streaming.",
                                "positive": {"test_case_id": "TC_SP_IND_001_P", "scenario": "Free-tier user subscribes to Individual Premium with valid credit card", "expected_result": "Subscription activated, ad-free streaming enabled"},
                                "negative": {"test_case_id": "TC_SP_IND_001_N", "scenario": "User enters expired credit card details during sign-up", "expected_result": "Error: Payment method declined"},
                                "edge": {"test_case_id": "TC_SP_IND_001_E", "scenario": "User attempts to subscribe while already on a Family plan", "expected_result": "Warning: Existing subscription must be cancelled before switching plans"}
                            },
                            {
                                "ac": "Given a user on the Premium sign-up page, When they apply a valid promotional code, Then the discount is reflected in the subscription price.",
                                "positive": {"test_case_id": "TC_SP_IND_002_P", "scenario": "User applies a valid 30-day free trial promo code", "expected_result": "Discount applied, price shows $0.00 for first month"},
                                "negative": {"test_case_id": "TC_SP_IND_002_N", "scenario": "User applies an expired promotional code", "expected_result": "Error: Promotional code has expired"},
                                "edge": {"test_case_id": "TC_SP_IND_002_E", "scenario": "User applies a promo code that has already been redeemed on their account", "expected_result": "Error: Promotional code already used on this account"}
                            },
                            {
                                "ac": "Given a new user signing up for Spotify Premium, When they choose the Student plan and provide university verification, Then the student discount is applied to their subscription.",
                                "positive": {"test_case_id": "TC_SP_STU_001_P", "scenario": "User provides valid .edu email and university is verified through SheerID", "expected_result": "Student discount applied, subscription at reduced rate"},
                                "negative": {"test_case_id": "TC_SP_STU_001_N", "scenario": "User provides a non-educational email for student verification", "expected_result": "Error: Email does not match an eligible educational institution"},
                                "edge": {"test_case_id": "TC_SP_STU_001_E", "scenario": "User's student status has expired but they attempt renewal", "expected_result": "Prompt to re-verify student status before renewal"}
                            },
                        ]
                    },
                    {
                        "story": "Family Plan Management",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify Premium Family plan holder, When they invite a family member via email, Then the invited member receives an invitation link to join the family plan.",
                                "positive": {"test_case_id": "TC_SP_FAM_001_P", "scenario": "Plan holder invites a family member with a valid email address", "expected_result": "Invitation email sent successfully with join link"},
                                "negative": {"test_case_id": "TC_SP_FAM_001_N", "scenario": "Plan holder invites a member with an invalid email format", "expected_result": "Error: Invalid email address"},
                                "edge": {"test_case_id": "TC_SP_FAM_001_E", "scenario": "Plan holder invites a 7th member when the family plan limit is 6", "expected_result": "Error: Maximum number of family members reached"}
                            },
                            {
                                "ac": "Given a Spotify Family plan member, When the plan holder removes them from the family plan, Then the removed member loses Premium access and is reverted to a free-tier account.",
                                "positive": {"test_case_id": "TC_SP_FAM_002_P", "scenario": "Plan holder removes a family member from the plan", "expected_result": "Member removed, reverted to free-tier with ads"},
                                "negative": {"test_case_id": "TC_SP_FAM_002_N", "scenario": "Plan holder tries to remove themselves from the plan", "expected_result": "Error: Plan holder cannot remove themselves; must cancel the plan"},
                                "edge": {"test_case_id": "TC_SP_FAM_002_E", "scenario": "Plan holder removes a member who is currently in the middle of a listening session", "expected_result": "Member removed, current session continues until next track, then reverts to free-tier"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Subscription Billing & Payments",
                "stories": [
                    {
                        "story": "Payment Method Update",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify Premium subscriber, When they update their payment method to a new valid credit card, Then the new card is saved and used for the next billing cycle.",
                                "positive": {"test_case_id": "TC_SP_PAY_001_P", "scenario": "User updates payment to a valid Visa card", "expected_result": "New payment method saved successfully"},
                                "negative": {"test_case_id": "TC_SP_PAY_001_N", "scenario": "User enters a card number with incorrect format", "expected_result": "Error: Invalid card number"},
                                "edge": {"test_case_id": "TC_SP_PAY_001_E", "scenario": "User updates payment method on the same day as billing date", "expected_result": "New card saved; current cycle charged to old card, next cycle to new card"}
                            },
                            {
                                "ac": "Given a Spotify Premium subscriber whose payment has failed, When they receive a payment failure notification, Then they are given a 7-day grace period to update their payment method before losing Premium access.",
                                "positive": {"test_case_id": "TC_SP_PAY_002_P", "scenario": "User updates payment within the 7-day grace period", "expected_result": "Payment processed, Premium access maintained"},
                                "negative": {"test_case_id": "TC_SP_PAY_002_N", "scenario": "User does not update payment within 7-day grace period", "expected_result": "Premium access revoked, account reverted to free-tier"},
                                "edge": {"test_case_id": "TC_SP_PAY_002_E", "scenario": "User updates payment on the 7th day just before midnight", "expected_result": "Payment processed at the last moment, Premium access maintained"}
                            },
                        ]
                    },
                    {
                        "story": "Subscription Cancellation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify Premium subscriber, When they cancel their subscription, Then they retain Premium access until the end of the current billing period.",
                                "positive": {"test_case_id": "TC_SP_CAN_001_P", "scenario": "User cancels subscription mid-billing cycle", "expected_result": "Subscription cancelled; Premium access retained until billing period end"},
                                "negative": {"test_case_id": "TC_SP_CAN_001_N", "scenario": "User on a free trial cancels and expects a refund", "expected_result": "No refund issued; access retained until trial end"},
                                "edge": {"test_case_id": "TC_SP_CAN_001_E", "scenario": "User cancels subscription on the last day of the billing cycle", "expected_result": "Subscription cancelled; Premium expires at end of day"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Spotify Duo Plan",
                "stories": [
                    {
                        "story": "Duo Plan Activation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given two users living at the same address, When the primary user subscribes to Spotify Duo and invites the second user, Then both users get individual Premium accounts linked under the Duo plan.",
                                "positive": {"test_case_id": "TC_SP_DUO_001_P", "scenario": "Primary user invites partner at the same verified address", "expected_result": "Both accounts upgraded to Premium under Duo plan"},
                                "negative": {"test_case_id": "TC_SP_DUO_001_N", "scenario": "Invited user has a different residential address than the primary", "expected_result": "Error: Both users must reside at the same address"},
                                "edge": {"test_case_id": "TC_SP_DUO_001_E", "scenario": "Primary user invites someone who already has an individual Premium plan", "expected_result": "Invited user prompted to cancel existing plan before joining Duo"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Spotify Music Discovery & Personalization",
        "features": [
            {
                "feature": "Discover Weekly Playlist",
                "stories": [
                    {
                        "story": "Weekly Playlist Generation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify user with listening history, When Monday arrives, Then a new Discover Weekly playlist is generated with 30 personalized song recommendations.",
                                "positive": {"test_case_id": "TC_SP_DW_001_P", "scenario": "User with 6 months of listening history receives Discover Weekly on Monday", "expected_result": "30-song personalized playlist generated and available"},
                                "negative": {"test_case_id": "TC_SP_DW_001_N", "scenario": "Brand new user with no listening history checks Discover Weekly", "expected_result": "Placeholder playlist shown with popular tracks; prompt to listen more for personalization"},
                                "edge": {"test_case_id": "TC_SP_DW_001_E", "scenario": "User who only listens to one genre receives Discover Weekly", "expected_result": "Playlist includes tracks from the single genre with subtle cross-genre recommendations"}
                            },
                            {
                                "ac": "Given a Spotify user, When they save a song from Discover Weekly to their library, Then the recommendation algorithm factors this preference into future playlists.",
                                "positive": {"test_case_id": "TC_SP_DW_002_P", "scenario": "User saves 5 songs from Discover Weekly across 3 weeks", "expected_result": "Next Discover Weekly reflects saved song preferences"},
                                "negative": {"test_case_id": "TC_SP_DW_002_N", "scenario": "User skips all songs in Discover Weekly without saving any", "expected_result": "Algorithm adjusts to reduce similar recommendations"},
                                "edge": {"test_case_id": "TC_SP_DW_002_E", "scenario": "User saves a song and immediately removes it from library", "expected_result": "Mixed signal registered; minor weight given to the brief save action"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Spotify Radio",
                "stories": [
                    {
                        "story": "Artist Radio Station",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify user, When they start an artist radio station, Then the station plays songs by the selected artist and similar artists.",
                                "positive": {"test_case_id": "TC_SP_RAD_001_P", "scenario": "User starts a radio station for 'Coldplay'", "expected_result": "Radio plays Coldplay songs mixed with similar artists like Radiohead, Muse"},
                                "negative": {"test_case_id": "TC_SP_RAD_001_N", "scenario": "User starts a radio station for an artist not available in their region", "expected_result": "Error: Artist not available in your region"},
                                "edge": {"test_case_id": "TC_SP_RAD_001_E", "scenario": "User starts a radio station for an artist with only 1 song on Spotify", "expected_result": "Radio plays the single song then fills with similar artist tracks"}
                            },
                        ]
                    },
                    {
                        "story": "Song Radio Generation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a user listening to a specific track, When they select 'Go to Song Radio', Then a radio station is generated with songs similar in tempo, genre, and mood.",
                                "positive": {"test_case_id": "TC_SP_RAD_002_P", "scenario": "User selects Song Radio for an upbeat pop track", "expected_result": "Radio station plays similar upbeat pop songs"},
                                "negative": {"test_case_id": "TC_SP_RAD_002_N", "scenario": "User selects Song Radio for a podcast episode", "expected_result": "Error: Song Radio is not available for podcast content"},
                                "edge": {"test_case_id": "TC_SP_RAD_002_E", "scenario": "User selects Song Radio for a 15-second interlude track", "expected_result": "Radio generates based on the album's genre and mood rather than the short track itself"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Spotify Wrapped",
                "stories": [
                    {
                        "story": "Annual Listening Summary",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify user at the end of the year, When they access Spotify Wrapped, Then they see their top artists, songs, genres, and total listening minutes for the year.",
                                "positive": {"test_case_id": "TC_SP_WRP_001_P", "scenario": "Active user with 12 months of listening accesses Wrapped in December", "expected_result": "Wrapped displays top 5 artists, songs, genres and total minutes"},
                                "negative": {"test_case_id": "TC_SP_WRP_001_N", "scenario": "User who created account in November accesses Wrapped", "expected_result": "Message: Not enough listening data to generate Wrapped"},
                                "edge": {"test_case_id": "TC_SP_WRP_001_E", "scenario": "User who only listened to podcasts and no music accesses Wrapped", "expected_result": "Wrapped displays top podcasts instead of music categories"}
                            },
                            {
                                "ac": "Given a Spotify user viewing Wrapped, When they tap 'Share to Social Media', Then a shareable card is generated with their listening stats.",
                                "positive": {"test_case_id": "TC_SP_WRP_002_P", "scenario": "User shares Wrapped card to Instagram Stories", "expected_result": "Shareable image card generated and posted to Instagram"},
                                "negative": {"test_case_id": "TC_SP_WRP_002_N", "scenario": "User attempts to share but has no social media apps installed", "expected_result": "Fallback option to copy share link or download image"},
                                "edge": {"test_case_id": "TC_SP_WRP_002_E", "scenario": "User shares Wrapped while on a very slow network connection", "expected_result": "Image cached locally; share queued and sent when connection improves"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Spotify Playlist Management",
        "features": [
            {
                "feature": "Collaborative Playlists",
                "stories": [
                    {
                        "story": "Creating a Collaborative Playlist",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify user, When they create a new playlist and enable collaboration, Then other invited users can add, remove, and reorder songs in the playlist.",
                                "positive": {"test_case_id": "TC_SP_COLLAB_001_P", "scenario": "User creates a collaborative playlist and shares the link with friends", "expected_result": "Friends can add and reorder songs in the shared playlist"},
                                "negative": {"test_case_id": "TC_SP_COLLAB_001_N", "scenario": "Non-invited user attempts to edit the collaborative playlist", "expected_result": "Error: You do not have permission to edit this playlist"},
                                "edge": {"test_case_id": "TC_SP_COLLAB_001_E", "scenario": "Two collaborators add the same song simultaneously", "expected_result": "Duplicate detected; only one instance of the song is added"}
                            },
                        ]
                    },
                    {
                        "story": "Playlist Folder Organization",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify user with multiple playlists, When they create a folder and drag playlists into it, Then the playlists are organized under the folder in the sidebar.",
                                "positive": {"test_case_id": "TC_SP_FOLD_001_P", "scenario": "User creates a 'Workout' folder and moves 5 playlists into it", "expected_result": "5 playlists nested under 'Workout' folder in sidebar"},
                                "negative": {"test_case_id": "TC_SP_FOLD_001_N", "scenario": "User tries to create a folder with an empty name", "expected_result": "Error: Folder name cannot be empty"},
                                "edge": {"test_case_id": "TC_SP_FOLD_001_E", "scenario": "User nests a folder inside another folder 5 levels deep", "expected_result": "Folder created; warning displayed about deep nesting affecting navigation"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Smart Shuffle",
                "stories": [
                    {
                        "story": "Enhanced Shuffle with Recommendations",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Spotify Premium user playing a playlist, When they enable Smart Shuffle, Then recommended songs are interspersed with existing playlist tracks.",
                                "positive": {"test_case_id": "TC_SP_SHUF_001_P", "scenario": "User enables Smart Shuffle on a 50-song rock playlist", "expected_result": "Playlist plays in shuffled order with recommended rock tracks inserted"},
                                "negative": {"test_case_id": "TC_SP_SHUF_001_N", "scenario": "Free-tier user attempts to enable Smart Shuffle", "expected_result": "Error: Smart Shuffle is a Premium feature"},
                                "edge": {"test_case_id": "TC_SP_SHUF_001_E", "scenario": "User enables Smart Shuffle on a playlist with only 1 song", "expected_result": "Recommended songs added to create a mini radio-like experience"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 2. UBER
# ============================================================
WEBSITES["Uber"] = [
    {
        "epic": "Uber Ride Booking & Management",
        "features": [
            {
                "feature": "Ride Request & Matching",
                "stories": [
                    {
                        "story": "Standard Ride Booking",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a registered Uber user with a valid payment method, When they enter a pickup and drop-off location, Then available ride options (UberX, Comfort, XL) are displayed with estimated fare and ETA.",
                                "positive": {"test_case_id": "TC_UB_RIDE_001_P", "scenario": "User requests a ride with valid pickup and drop-off in a serviced area", "expected_result": "Ride options displayed with fare estimates and driver ETA"},
                                "negative": {"test_case_id": "TC_UB_RIDE_001_N", "scenario": "User enters a drop-off location outside Uber's service area", "expected_result": "Error: Drop-off location is not within our service area"},
                                "edge": {"test_case_id": "TC_UB_RIDE_001_E", "scenario": "User requests a ride during surge pricing with 3x multiplier", "expected_result": "Surge pricing warning displayed; user must confirm before booking"}
                            },
                            {
                                "ac": "Given an Uber user who has requested a ride, When a driver accepts the request, Then the user sees the driver's name, photo, vehicle details, and real-time location on the map.",
                                "positive": {"test_case_id": "TC_UB_RIDE_002_P", "scenario": "Driver accepts ride request within 30 seconds", "expected_result": "Driver details and live map tracking displayed to rider"},
                                "negative": {"test_case_id": "TC_UB_RIDE_002_N", "scenario": "No drivers are available in the area", "expected_result": "Message: No drivers available nearby. Try again in a few minutes"},
                                "edge": {"test_case_id": "TC_UB_RIDE_002_E", "scenario": "Driver accepts but is 25 minutes away", "expected_result": "Long ETA warning displayed with option to cancel and rebook"}
                            },
                            {
                                "ac": "Given an Uber user waiting for a ride, When they cancel the ride after the free cancellation window, Then a cancellation fee is charged to their payment method.",
                                "positive": {"test_case_id": "TC_UB_RIDE_003_P", "scenario": "User cancels ride within the free 2-minute cancellation window", "expected_result": "Ride cancelled with no fee charged"},
                                "negative": {"test_case_id": "TC_UB_RIDE_003_N", "scenario": "User cancels ride 5 minutes after driver was assigned", "expected_result": "Cancellation fee applied to the user's payment method"},
                                "edge": {"test_case_id": "TC_UB_RIDE_003_E", "scenario": "User cancels ride exactly at the 2-minute boundary", "expected_result": "System processes as free cancellation due to boundary tolerance"}
                            },
                        ]
                    },
                    {
                        "story": "Scheduled Ride Booking",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber user, When they schedule a ride for a future date and time, Then the ride is confirmed and a reminder notification is sent 30 minutes before pickup.",
                                "positive": {"test_case_id": "TC_UB_SCHED_001_P", "scenario": "User schedules a ride for tomorrow at 8:00 AM", "expected_result": "Ride scheduled, reminder sent at 7:30 AM"},
                                "negative": {"test_case_id": "TC_UB_SCHED_001_N", "scenario": "User tries to schedule a ride for a time in the past", "expected_result": "Error: Cannot schedule rides for past dates or times"},
                                "edge": {"test_case_id": "TC_UB_SCHED_001_E", "scenario": "User schedules a ride 30 days in advance", "expected_result": "Error: Rides can only be scheduled up to 7 days in advance"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Ride Safety Features",
                "stories": [
                    {
                        "story": "Share Trip Status",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber rider on an active trip, When they tap 'Share Trip Status', Then their real-time trip details and location are shared with selected contacts.",
                                "positive": {"test_case_id": "TC_UB_SAFE_001_P", "scenario": "Rider shares trip status with 2 emergency contacts", "expected_result": "Contacts receive a link with live trip tracking"},
                                "negative": {"test_case_id": "TC_UB_SAFE_001_N", "scenario": "Rider attempts to share trip status with no contacts saved", "expected_result": "Prompt to add emergency contacts before sharing"},
                                "edge": {"test_case_id": "TC_UB_SAFE_001_E", "scenario": "Rider shares trip but the contact's phone has no internet", "expected_result": "SMS fallback sent with trip details and estimated arrival time"}
                            },
                        ]
                    },
                    {
                        "story": "Emergency SOS Button",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber rider feeling unsafe during a trip, When they press the SOS button, Then local emergency services are contacted and the trip details are shared with Uber's safety team.",
                                "positive": {"test_case_id": "TC_UB_SOS_001_P", "scenario": "Rider presses SOS during an active trip", "expected_result": "Emergency services contacted, trip details shared with safety team"},
                                "negative": {"test_case_id": "TC_UB_SOS_001_N", "scenario": "Rider presses SOS when there is no active trip", "expected_result": "Standard emergency call initiated without Uber trip context"},
                                "edge": {"test_case_id": "TC_UB_SOS_001_E", "scenario": "Rider presses SOS but device has no cellular signal", "expected_result": "Emergency call attempted; trip details queued and sent when signal is restored"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Uber Eats Food Delivery",
        "features": [
            {
                "feature": "Restaurant Discovery & Ordering",
                "stories": [
                    {
                        "story": "Restaurant Search & Filtering",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber Eats user, When they search for restaurants by cuisine type, Then a list of matching restaurants is displayed sorted by rating and distance.",
                                "positive": {"test_case_id": "TC_UE_SRCH_001_P", "scenario": "User searches for 'Italian' restaurants in their delivery zone", "expected_result": "List of Italian restaurants displayed sorted by rating"},
                                "negative": {"test_case_id": "TC_UE_SRCH_001_N", "scenario": "User searches for a cuisine with no restaurants nearby", "expected_result": "Message: No restaurants found for this cuisine in your area"},
                                "edge": {"test_case_id": "TC_UE_SRCH_001_E", "scenario": "User searches for restaurants at 2 AM when most are closed", "expected_result": "Only late-night open restaurants shown; message about limited availability"}
                            },
                            {
                                "ac": "Given an Uber Eats user, When they apply dietary filters (vegan, gluten-free, halal), Then only restaurants and menu items matching those filters are displayed.",
                                "positive": {"test_case_id": "TC_UE_FILT_001_P", "scenario": "User applies 'Vegan' filter", "expected_result": "Only restaurants with vegan options displayed"},
                                "negative": {"test_case_id": "TC_UE_FILT_001_N", "scenario": "User applies conflicting filters that yield no results", "expected_result": "Message: No restaurants match all selected filters"},
                                "edge": {"test_case_id": "TC_UE_FILT_001_E", "scenario": "User applies 5 dietary filters simultaneously", "expected_result": "Results narrowed significantly; suggestion to reduce filters for more options"}
                            },
                        ]
                    },
                    {
                        "story": "Food Order Placement",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber Eats user with items in their cart, When they proceed to checkout and confirm the order, Then the order is placed and a confirmation with estimated delivery time is shown.",
                                "positive": {"test_case_id": "TC_UE_ORD_001_P", "scenario": "User places an order with 3 items from the same restaurant", "expected_result": "Order confirmed with 30-minute estimated delivery time"},
                                "negative": {"test_case_id": "TC_UE_ORD_001_N", "scenario": "User tries to place an order but the restaurant has closed", "expected_result": "Error: Restaurant is currently closed. Order cannot be placed"},
                                "edge": {"test_case_id": "TC_UE_ORD_001_E", "scenario": "User places an order with items totaling below the restaurant's minimum order amount", "expected_result": "Error: Minimum order amount of $15 not met. Add more items to proceed"}
                            },
                            {
                                "ac": "Given an Uber Eats user, When they add special instructions to a menu item, Then the instructions are displayed to the restaurant when the order is received.",
                                "positive": {"test_case_id": "TC_UE_ORD_002_P", "scenario": "User adds 'No onions, extra cheese' as special instructions", "expected_result": "Instructions saved and visible to restaurant on order receipt"},
                                "negative": {"test_case_id": "TC_UE_ORD_002_N", "scenario": "User enters special instructions exceeding 500-character limit", "expected_result": "Error: Special instructions cannot exceed 500 characters"},
                                "edge": {"test_case_id": "TC_UE_ORD_002_E", "scenario": "User adds instructions with special characters and emojis", "expected_result": "Instructions saved; special characters rendered correctly to restaurant"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Delivery Tracking & Communication",
                "stories": [
                    {
                        "story": "Real-Time Delivery Tracking",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber Eats user with an active order, When the delivery partner picks up the food, Then the user can track the delivery partner's location in real-time on the map.",
                                "positive": {"test_case_id": "TC_UE_TRACK_001_P", "scenario": "Delivery partner picks up food and heads toward the user", "expected_result": "Live map shows delivery partner's real-time location and updated ETA"},
                                "negative": {"test_case_id": "TC_UE_TRACK_001_N", "scenario": "GPS on the delivery partner's device is disabled", "expected_result": "Message: Unable to track delivery partner's location. Contact support for updates"},
                                "edge": {"test_case_id": "TC_UE_TRACK_001_E", "scenario": "Delivery partner takes a significantly longer route than expected", "expected_result": "Updated ETA displayed; notification sent about the delay"}
                            },
                        ]
                    },
                    {
                        "story": "Contacting Delivery Partner",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber Eats user with an active delivery, When they tap the message icon, Then they can send a text message to the delivery partner through the app.",
                                "positive": {"test_case_id": "TC_UE_MSG_001_P", "scenario": "User sends delivery instructions via in-app chat", "expected_result": "Message delivered to delivery partner's app"},
                                "negative": {"test_case_id": "TC_UE_MSG_001_N", "scenario": "User tries to message after the delivery is completed", "expected_result": "Error: Messaging is only available during active deliveries"},
                                "edge": {"test_case_id": "TC_UE_MSG_001_E", "scenario": "User sends a message but delivery partner's app is in background", "expected_result": "Push notification sent to delivery partner with the message"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Uber Driver Partner Platform",
        "features": [
            {
                "feature": "Driver Earnings & Analytics",
                "stories": [
                    {
                        "story": "Earnings Dashboard",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber driver partner, When they open the earnings dashboard, Then they see a breakdown of daily, weekly, and monthly earnings including tips, bonuses, and surge pay.",
                                "positive": {"test_case_id": "TC_UB_DRV_001_P", "scenario": "Driver views earnings for the current week", "expected_result": "Dashboard shows detailed breakdown: base fares, tips, bonuses, surge pay"},
                                "negative": {"test_case_id": "TC_UB_DRV_001_N", "scenario": "New driver with no completed trips views earnings", "expected_result": "Empty dashboard with message: Complete your first trip to start earning"},
                                "edge": {"test_case_id": "TC_UB_DRV_001_E", "scenario": "Driver views earnings for a week with a disputed fare", "expected_result": "Disputed amount shown as pending with link to resolution center"}
                            },
                        ]
                    },
                    {
                        "story": "Instant Cash Out",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Uber driver with available earnings, When they request an instant cash out, Then the earnings are transferred to their linked debit card within 30 minutes.",
                                "positive": {"test_case_id": "TC_UB_DRV_002_P", "scenario": "Driver requests cash out of $150 to linked debit card", "expected_result": "Transfer initiated, funds available within 30 minutes"},
                                "negative": {"test_case_id": "TC_UB_DRV_002_N", "scenario": "Driver requests cash out with no linked debit card", "expected_result": "Error: Please link a debit card to use instant cash out"},
                                "edge": {"test_case_id": "TC_UB_DRV_002_E", "scenario": "Driver requests cash out when available balance is $0.50", "expected_result": "Error: Minimum cash out amount is $5.00"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 3. LINKEDIN
# ============================================================
WEBSITES["LinkedIn"] = [
    {
        "epic": "LinkedIn Professional Profile Management",
        "features": [
            {
                "feature": "Profile Creation & Editing",
                "stories": [
                    {
                        "story": "Work Experience Section",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a LinkedIn user editing their profile, When they add a new work experience with company name, title, and dates, Then the experience is saved and displayed on their profile in chronological order.",
                                "positive": {"test_case_id": "TC_LI_PROF_001_P", "scenario": "User adds a valid work experience with all required fields", "expected_result": "Work experience saved and displayed chronologically on profile"},
                                "negative": {"test_case_id": "TC_LI_PROF_001_N", "scenario": "User submits work experience without a company name", "expected_result": "Error: Company name is required"},
                                "edge": {"test_case_id": "TC_LI_PROF_001_E", "scenario": "User adds a work experience with an end date before the start date", "expected_result": "Error: End date cannot be before start date"}
                            },
                            {
                                "ac": "Given a LinkedIn user, When they add a company that is not yet on LinkedIn, Then they can manually enter the company name and it appears on their profile.",
                                "positive": {"test_case_id": "TC_LI_PROF_002_P", "scenario": "User types a new company name not in LinkedIn's database", "expected_result": "Company name saved as free-text entry on the profile"},
                                "negative": {"test_case_id": "TC_LI_PROF_002_N", "scenario": "User enters a company name with only special characters", "expected_result": "Error: Company name must contain alphanumeric characters"},
                                "edge": {"test_case_id": "TC_LI_PROF_002_E", "scenario": "User enters a company name exceeding 200 characters", "expected_result": "Error: Company name cannot exceed 200 characters"}
                            },
                        ]
                    },
                    {
                        "story": "Skills & Endorsements",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a LinkedIn user, When they add a skill to their profile, Then the skill is displayed and connections can endorse them for it.",
                                "positive": {"test_case_id": "TC_LI_SKILL_001_P", "scenario": "User adds 'Python' as a skill", "expected_result": "Skill added to profile, endorsement button available for connections"},
                                "negative": {"test_case_id": "TC_LI_SKILL_001_N", "scenario": "User tries to add a skill that already exists on their profile", "expected_result": "Error: This skill is already on your profile"},
                                "edge": {"test_case_id": "TC_LI_SKILL_001_E", "scenario": "User attempts to add a 51st skill when the maximum is 50", "expected_result": "Error: Maximum of 50 skills reached. Remove a skill to add a new one"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Profile Visibility & Privacy",
                "stories": [
                    {
                        "story": "Profile Viewing Mode",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a LinkedIn user, When they enable 'Private Mode' for profile viewing, Then they can browse other profiles without the profile owner seeing their name in 'Who viewed your profile'.",
                                "positive": {"test_case_id": "TC_LI_PRIV_001_P", "scenario": "User enables Private Mode and views another user's profile", "expected_result": "Profile viewed anonymously; viewer not shown in 'Who viewed your profile'"},
                                "negative": {"test_case_id": "TC_LI_PRIV_001_N", "scenario": "Free user enables Private Mode and tries to see who viewed their own profile", "expected_result": "Warning: Enabling Private Mode also hides who viewed your profile"},
                                "edge": {"test_case_id": "TC_LI_PRIV_001_E", "scenario": "User toggles between Private and Public mode rapidly", "expected_result": "Most recent setting applied; views during transition use the mode active at time of view"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "LinkedIn Job Search & Applications",
        "features": [
            {
                "feature": "Job Search & Filters",
                "stories": [
                    {
                        "story": "Advanced Job Search",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a LinkedIn user on the Jobs page, When they search for a job title and apply filters for location, experience level, and remote work, Then matching job listings are displayed.",
                                "positive": {"test_case_id": "TC_LI_JOB_001_P", "scenario": "User searches for 'Software Engineer' remote jobs in the US", "expected_result": "Matching remote software engineer positions displayed"},
                                "negative": {"test_case_id": "TC_LI_JOB_001_N", "scenario": "User searches with filters that yield no results", "expected_result": "Message: No jobs found matching your criteria. Try broadening your search"},
                                "edge": {"test_case_id": "TC_LI_JOB_001_E", "scenario": "User searches for a very niche job title with only 1 posting worldwide", "expected_result": "Single result displayed with suggestion to explore related titles"}
                            },
                        ]
                    },
                    {
                        "story": "Job Alerts Setup",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a LinkedIn user, When they set up a job alert for specific criteria, Then they receive email and push notifications when new matching jobs are posted.",
                                "positive": {"test_case_id": "TC_LI_JOB_002_P", "scenario": "User creates a job alert for 'Product Manager' in New York", "expected_result": "Alert saved; notifications sent when matching jobs are posted"},
                                "negative": {"test_case_id": "TC_LI_JOB_002_N", "scenario": "User tries to create an alert without any search criteria", "expected_result": "Error: At least one search criterion is required for job alerts"},
                                "edge": {"test_case_id": "TC_LI_JOB_002_E", "scenario": "User creates 25 job alerts exceeding the 20-alert limit", "expected_result": "Error: Maximum of 20 job alerts reached. Delete an existing alert to create a new one"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Job Application Management",
                "stories": [
                    {
                        "story": "Easy Apply",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a LinkedIn user viewing a job with 'Easy Apply' enabled, When they submit their application with a resume, Then the application is sent to the employer and marked as 'Applied' in their job tracker.",
                                "positive": {"test_case_id": "TC_LI_APP_001_P", "scenario": "User submits Easy Apply with uploaded resume and all required fields", "expected_result": "Application submitted, status shows 'Applied' in job tracker"},
                                "negative": {"test_case_id": "TC_LI_APP_001_N", "scenario": "User submits Easy Apply without attaching a required resume", "expected_result": "Error: Resume is required for this application"},
                                "edge": {"test_case_id": "TC_LI_APP_001_E", "scenario": "User uploads a resume exceeding the 5MB file size limit", "expected_result": "Error: Resume file size cannot exceed 5MB"}
                            },
                            {
                                "ac": "Given a LinkedIn user who has applied for a job, When the employer updates the application status, Then the user receives a notification with the status change.",
                                "positive": {"test_case_id": "TC_LI_APP_002_P", "scenario": "Employer moves application to 'Interview' stage", "expected_result": "User receives notification: Application moved to Interview stage"},
                                "negative": {"test_case_id": "TC_LI_APP_002_N", "scenario": "Employer rejects the application", "expected_result": "User receives notification: Application not selected for this role"},
                                "edge": {"test_case_id": "TC_LI_APP_002_E", "scenario": "Employer updates status while user has notifications disabled", "expected_result": "Status updated in job tracker; email sent as fallback notification"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "LinkedIn Premium & Sales Navigator",
        "features": [
            {
                "feature": "InMail Messaging",
                "stories": [
                    {
                        "story": "Sending InMail to Non-Connections",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a LinkedIn Premium user, When they send an InMail to a non-connection, Then the message is delivered to the recipient's inbox with an InMail label.",
                                "positive": {"test_case_id": "TC_LI_INMAIL_001_P", "scenario": "Premium user sends InMail with a subject and message body", "expected_result": "InMail delivered to recipient's inbox"},
                                "negative": {"test_case_id": "TC_LI_INMAIL_001_N", "scenario": "Free user attempts to send InMail", "expected_result": "Error: InMail is a Premium feature. Upgrade to send messages to non-connections"},
                                "edge": {"test_case_id": "TC_LI_INMAIL_001_E", "scenario": "Premium user sends InMail to a user who has disabled InMail reception", "expected_result": "Error: This user is not accepting InMail messages"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 4. ZOMATO
# ============================================================
WEBSITES["Zomato"] = [
    {
        "epic": "Zomato Food Delivery & Ordering",
        "features": [
            {
                "feature": "Restaurant Search & Menu",
                "stories": [
                    {
                        "story": "Location-Based Restaurant Discovery",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zomato user with location services enabled, When they open the app, Then nearby restaurants are displayed with ratings, delivery time, and cost for two.",
                                "positive": {"test_case_id": "TC_ZM_DISC_001_P", "scenario": "User opens app with GPS enabled in a well-served area", "expected_result": "Nearby restaurants listed with ratings, delivery time, cost for two"},
                                "negative": {"test_case_id": "TC_ZM_DISC_001_N", "scenario": "User opens app with location services disabled", "expected_result": "Prompt: Enable location services or enter delivery address manually"},
                                "edge": {"test_case_id": "TC_ZM_DISC_001_E", "scenario": "User opens app from a remote area with no restaurant partners", "expected_result": "Message: No restaurants available in your area. Try a different delivery address"}
                            },
                        ]
                    },
                    {
                        "story": "Menu Browsing & Customization",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zomato user viewing a restaurant's menu, When they select a customizable item, Then available customization options (size, toppings, spice level) are displayed.",
                                "positive": {"test_case_id": "TC_ZM_MENU_001_P", "scenario": "User selects a pizza with customizable toppings", "expected_result": "Customization options displayed: size, crust type, toppings"},
                                "negative": {"test_case_id": "TC_ZM_MENU_001_N", "scenario": "User selects an item marked as 'Currently Unavailable'", "expected_result": "Error: This item is currently unavailable"},
                                "edge": {"test_case_id": "TC_ZM_MENU_001_E", "scenario": "User adds maximum number of free toppings and then adds a paid topping", "expected_result": "Extra topping charge added to the item price"}
                            },
                            {
                                "ac": "Given a Zomato user, When they toggle the Veg Only filter, Then only vegetarian items are displayed in the restaurant menu.",
                                "positive": {"test_case_id": "TC_ZM_MENU_002_P", "scenario": "User enables Veg Only filter on a restaurant with both veg and non-veg items", "expected_result": "Only vegetarian items displayed in the menu"},
                                "negative": {"test_case_id": "TC_ZM_MENU_002_N", "scenario": "User enables Veg Only filter on a purely non-veg restaurant", "expected_result": "Message: No vegetarian items available at this restaurant"},
                                "edge": {"test_case_id": "TC_ZM_MENU_002_E", "scenario": "User enables Veg Only filter on a restaurant where all items are already vegetarian", "expected_result": "All items displayed; filter indicator shows active but no change in results"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Order Management & Tracking",
                "stories": [
                    {
                        "story": "Live Order Tracking",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zomato user who has placed an order, When the order status changes (Placed, Preparing, Out for Delivery, Delivered), Then the user receives real-time status updates.",
                                "positive": {"test_case_id": "TC_ZM_TRACK_001_P", "scenario": "Restaurant starts preparing the order", "expected_result": "Status updated to 'Preparing' with real-time progress bar"},
                                "negative": {"test_case_id": "TC_ZM_TRACK_001_N", "scenario": "Restaurant cancels the order after accepting", "expected_result": "Notification: Your order has been cancelled by the restaurant. Refund initiated"},
                                "edge": {"test_case_id": "TC_ZM_TRACK_001_E", "scenario": "Delivery partner's app crashes during delivery", "expected_result": "Last known location displayed; message about temporary tracking interruption"}
                            },
                        ]
                    },
                    {
                        "story": "Order Rating & Feedback",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zomato user whose order was delivered, When they rate the order and provide feedback, Then the rating is saved and reflected on the restaurant's page.",
                                "positive": {"test_case_id": "TC_ZM_RATE_001_P", "scenario": "User gives 5-star rating with positive feedback text", "expected_result": "Rating and review saved, displayed on restaurant page"},
                                "negative": {"test_case_id": "TC_ZM_RATE_001_N", "scenario": "User submits a rating without selecting any stars", "expected_result": "Error: Please select a star rating before submitting"},
                                "edge": {"test_case_id": "TC_ZM_RATE_001_E", "scenario": "User tries to rate an order after the 7-day review window has passed", "expected_result": "Error: Review window has expired for this order"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Zomato Pro Membership",
        "features": [
            {
                "feature": "Pro Membership Benefits",
                "stories": [
                    {
                        "story": "Free Delivery on Pro Orders",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zomato Pro member, When they place an order from a Pro-tagged restaurant, Then the delivery fee is waived.",
                                "positive": {"test_case_id": "TC_ZM_PRO_001_P", "scenario": "Pro member orders from a Pro-tagged restaurant", "expected_result": "Delivery fee waived, order total reflects no delivery charge"},
                                "negative": {"test_case_id": "TC_ZM_PRO_001_N", "scenario": "Pro member orders from a non-Pro restaurant", "expected_result": "Standard delivery fee applied to the order"},
                                "edge": {"test_case_id": "TC_ZM_PRO_001_E", "scenario": "Pro membership expires mid-checkout", "expected_result": "Delivery fee added back; user notified about membership expiry"}
                            },
                        ]
                    },
                    {
                        "story": "Pro Exclusive Discounts",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zomato Pro member browsing restaurants, When they view a Pro-tagged restaurant, Then exclusive Pro discounts are displayed on eligible items.",
                                "positive": {"test_case_id": "TC_ZM_PRO_002_P", "scenario": "Pro member views a restaurant offering 30% Pro discount", "expected_result": "Discounted prices displayed with Pro badge indicator"},
                                "negative": {"test_case_id": "TC_ZM_PRO_002_N", "scenario": "Non-Pro user tries to access Pro discounts", "expected_result": "Pro discount shown as locked with upgrade prompt"},
                                "edge": {"test_case_id": "TC_ZM_PRO_002_E", "scenario": "Pro discount combined with a promotional coupon", "expected_result": "Only the higher discount applied; both discounts cannot be stacked"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Zomato Table Reservation & Dining",
        "features": [
            {
                "feature": "Table Booking",
                "stories": [
                    {
                        "story": "Restaurant Table Reservation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zomato user, When they select a restaurant, date, time, and party size for a reservation, Then the reservation is confirmed and a confirmation notification is sent.",
                                "positive": {"test_case_id": "TC_ZM_RES_001_P", "scenario": "User books a table for 4 at 7 PM tomorrow", "expected_result": "Reservation confirmed, confirmation notification and email sent"},
                                "negative": {"test_case_id": "TC_ZM_RES_001_N", "scenario": "User tries to book a table for a time when the restaurant is closed", "expected_result": "Error: Restaurant is closed at the selected time"},
                                "edge": {"test_case_id": "TC_ZM_RES_001_E", "scenario": "User books a table for a party of 20 at a restaurant with max capacity of 15", "expected_result": "Error: Party size exceeds restaurant's maximum group booking capacity"}
                            },
                            {
                                "ac": "Given a Zomato user with an active reservation, When they cancel the reservation more than 1 hour before the booking time, Then the reservation is cancelled without any penalty.",
                                "positive": {"test_case_id": "TC_ZM_RES_002_P", "scenario": "User cancels reservation 3 hours before booking time", "expected_result": "Reservation cancelled, no penalty applied"},
                                "negative": {"test_case_id": "TC_ZM_RES_002_N", "scenario": "User cancels reservation 30 minutes before booking time", "expected_result": "Cancellation processed with a late cancellation fee"},
                                "edge": {"test_case_id": "TC_ZM_RES_002_E", "scenario": "User cancels reservation exactly 1 hour before booking time", "expected_result": "Reservation cancelled at the boundary; no penalty applied per policy"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 5. YOUTUBE
# ============================================================
WEBSITES["YouTube"] = [
    {
        "epic": "YouTube Content Consumption & Discovery",
        "features": [
            {
                "feature": "Video Search & Recommendations",
                "stories": [
                    {
                        "story": "Search with Filters",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube user, When they search for a keyword and apply filters (upload date, duration, type), Then the search results are refined according to the selected filters.",
                                "positive": {"test_case_id": "TC_YT_SRCH_001_P", "scenario": "User searches 'Python tutorial' filtered by 'This week' and '10-20 minutes'", "expected_result": "Results show recent Python tutorials between 10-20 minutes"},
                                "negative": {"test_case_id": "TC_YT_SRCH_001_N", "scenario": "User searches with highly specific filters yielding no results", "expected_result": "Message: No results found. Try different filters or a broader search"},
                                "edge": {"test_case_id": "TC_YT_SRCH_001_E", "scenario": "User searches for a term that is a mix of multiple languages", "expected_result": "Results include content from all matched languages, prioritizing user's language preference"}
                            },
                        ]
                    },
                    {
                        "story": "Home Page Recommendations",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a logged-in YouTube user, When they visit the home page, Then personalized video recommendations are displayed based on their watch history and subscriptions.",
                                "positive": {"test_case_id": "TC_YT_REC_001_P", "scenario": "User who watches cooking videos visits the home page", "expected_result": "Home page shows cooking-related recommendations mixed with trending content"},
                                "negative": {"test_case_id": "TC_YT_REC_001_N", "scenario": "User with cleared watch history visits the home page", "expected_result": "Trending and popular videos shown instead of personalized content"},
                                "edge": {"test_case_id": "TC_YT_REC_001_E", "scenario": "User who watches content in 3 different languages visits home page", "expected_result": "Recommendations shown in all 3 languages, grouped by relevance"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Video Playback Controls",
                "stories": [
                    {
                        "story": "Playback Speed Adjustment",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube user watching a video, When they change the playback speed, Then the video plays at the selected speed while maintaining audio clarity.",
                                "positive": {"test_case_id": "TC_YT_PLAY_001_P", "scenario": "User sets playback speed to 1.5x", "expected_result": "Video plays at 1.5x speed with clear audio"},
                                "negative": {"test_case_id": "TC_YT_PLAY_001_N", "scenario": "User tries to set playback speed on a live stream", "expected_result": "Error: Playback speed adjustment is not available for live content"},
                                "edge": {"test_case_id": "TC_YT_PLAY_001_E", "scenario": "User sets playback speed to 0.25x on a very long video", "expected_result": "Video plays at 0.25x; progress bar and time remaining updated accordingly"}
                            },
                        ]
                    },
                    {
                        "story": "Closed Captions & Subtitles",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube user watching a video with available captions, When they enable closed captions, Then subtitles are displayed in sync with the audio.",
                                "positive": {"test_case_id": "TC_YT_CC_001_P", "scenario": "User enables English captions on a video with manual captions", "expected_result": "Accurate subtitles displayed in sync with the audio"},
                                "negative": {"test_case_id": "TC_YT_CC_001_N", "scenario": "User enables captions on a video with no caption track available", "expected_result": "Option greyed out with tooltip: No captions available for this video"},
                                "edge": {"test_case_id": "TC_YT_CC_001_E", "scenario": "User enables auto-generated captions on a video with heavy background music", "expected_result": "Auto-generated captions displayed with reduced accuracy; disclaimer shown about auto-generation"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "YouTube Premium & Subscriptions",
        "features": [
            {
                "feature": "YouTube Premium Features",
                "stories": [
                    {
                        "story": "Ad-Free Video Viewing",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube Premium subscriber, When they watch any video, Then no ads are displayed before, during, or after the video.",
                                "positive": {"test_case_id": "TC_YT_PREM_001_P", "scenario": "Premium user watches a monetized video", "expected_result": "Video plays without any ad interruptions"},
                                "negative": {"test_case_id": "TC_YT_PREM_001_N", "scenario": "Free user watches a monetized video", "expected_result": "Pre-roll and mid-roll ads shown during the video"},
                                "edge": {"test_case_id": "TC_YT_PREM_001_E", "scenario": "Premium subscription expires while user is watching a video", "expected_result": "Current video continues ad-free; next video played with ads"}
                            },
                        ]
                    },
                    {
                        "story": "Background Playback",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube Premium subscriber on mobile, When they minimize the app or lock their screen, Then the video audio continues playing in the background.",
                                "positive": {"test_case_id": "TC_YT_PREM_002_P", "scenario": "Premium user minimizes the YouTube app while watching a music video", "expected_result": "Audio continues playing in background with mini player controls in notification bar"},
                                "negative": {"test_case_id": "TC_YT_PREM_002_N", "scenario": "Free user minimizes the YouTube app", "expected_result": "Playback paused; prompt to subscribe to Premium for background play"},
                                "edge": {"test_case_id": "TC_YT_PREM_002_E", "scenario": "Premium user receives a phone call while background playback is active", "expected_result": "Playback paused during call, resumes automatically after call ends"}
                            },
                        ]
                    },
                    {
                        "story": "Offline Video Download",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube Premium subscriber, When they download a video for offline viewing, Then the video is saved to the device and available without internet.",
                                "positive": {"test_case_id": "TC_YT_DL_001_P", "scenario": "Premium user downloads a 10-minute video over Wi-Fi", "expected_result": "Video downloaded and playable offline"},
                                "negative": {"test_case_id": "TC_YT_DL_001_N", "scenario": "Free user attempts to download a video", "expected_result": "Error: Video downloads are a Premium feature"},
                                "edge": {"test_case_id": "TC_YT_DL_001_E", "scenario": "Premium user downloads a video when device storage is nearly full", "expected_result": "Error: Insufficient storage. Free up space to download this video"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "YouTube Channel Management & Creator Studio",
        "features": [
            {
                "feature": "Video Upload & Publishing",
                "stories": [
                    {
                        "story": "Video Upload Process",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube creator, When they upload a video with a title, description, and thumbnail, Then the video is processed and published on their channel.",
                                "positive": {"test_case_id": "TC_YT_UPL_001_P", "scenario": "Creator uploads a 1080p video with all metadata filled", "expected_result": "Video processed and published on channel within minutes"},
                                "negative": {"test_case_id": "TC_YT_UPL_001_N", "scenario": "Creator uploads a video without a title", "expected_result": "Error: Video title is required"},
                                "edge": {"test_case_id": "TC_YT_UPL_001_E", "scenario": "Creator uploads a 12-hour long video exceeding default upload limit", "expected_result": "Error: Video exceeds maximum upload length. Verify account to upload longer videos"}
                            },
                        ]
                    },
                    {
                        "story": "Video Monetization Settings",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube creator in the Partner Program, When they enable monetization on a video, Then ads are placed on the video and revenue is tracked in the analytics dashboard.",
                                "positive": {"test_case_id": "TC_YT_MON_001_P", "scenario": "Partner Program creator enables monetization on a new upload", "expected_result": "Monetization enabled; ad placements configured; revenue tracking active"},
                                "negative": {"test_case_id": "TC_YT_MON_001_N", "scenario": "Creator not in Partner Program tries to enable monetization", "expected_result": "Error: You must be in the YouTube Partner Program to monetize videos"},
                                "edge": {"test_case_id": "TC_YT_MON_001_E", "scenario": "Creator enables monetization on a video flagged for copyright claim", "expected_result": "Monetization enabled but revenue shared with copyright claimant as per policy"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "YouTube Analytics",
                "stories": [
                    {
                        "story": "Channel Performance Dashboard",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a YouTube creator, When they open YouTube Studio analytics, Then they see views, watch time, subscriber count, and revenue metrics for the selected time period.",
                                "positive": {"test_case_id": "TC_YT_ANLYT_001_P", "scenario": "Creator views analytics for the past 28 days", "expected_result": "Dashboard shows views, watch hours, new subscribers, estimated revenue"},
                                "negative": {"test_case_id": "TC_YT_ANLYT_001_N", "scenario": "New creator with no published videos opens analytics", "expected_result": "Empty dashboard with message: Publish your first video to see analytics"},
                                "edge": {"test_case_id": "TC_YT_ANLYT_001_E", "scenario": "Creator views analytics for a custom date range spanning 2 years", "expected_result": "Analytics rendered with monthly aggregation for readability over large time ranges"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 6. PAYPAL
# ============================================================
WEBSITES["PayPal"] = [
    {
        "epic": "PayPal Payment Processing",
        "features": [
            {
                "feature": "Send & Receive Money",
                "stories": [
                    {
                        "story": "Sending Money to Contacts",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a PayPal user with a funded account, When they send money to another PayPal user using their email, Then the payment is processed and the recipient receives the funds.",
                                "positive": {"test_case_id": "TC_PP_SEND_001_P", "scenario": "User sends $50 to a valid PayPal email address", "expected_result": "Payment processed; recipient receives $50 and gets email notification"},
                                "negative": {"test_case_id": "TC_PP_SEND_001_N", "scenario": "User sends money to an email not associated with any PayPal account", "expected_result": "Recipient receives email invitation to create a PayPal account to claim funds"},
                                "edge": {"test_case_id": "TC_PP_SEND_001_E", "scenario": "User sends $0.01 as a payment", "expected_result": "Payment processed; minimum transaction amount met"}
                            },
                            {
                                "ac": "Given a PayPal user, When they request money from another user by entering the amount and a note, Then the recipient receives a payment request notification.",
                                "positive": {"test_case_id": "TC_PP_REQ_001_P", "scenario": "User requests $25 from a contact for dinner split", "expected_result": "Payment request sent; recipient sees request with note in their PayPal app"},
                                "negative": {"test_case_id": "TC_PP_REQ_001_N", "scenario": "User tries to request money without entering an amount", "expected_result": "Error: Amount is required to send a request"},
                                "edge": {"test_case_id": "TC_PP_REQ_001_E", "scenario": "User requests money from someone who has blocked them", "expected_result": "Error: Unable to send request to this user"}
                            },
                        ]
                    },
                    {
                        "story": "International Money Transfer",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a PayPal user, When they send money internationally, Then the currency conversion rate is displayed and the recipient receives the amount in their local currency.",
                                "positive": {"test_case_id": "TC_PP_INTL_001_P", "scenario": "US user sends $100 to a UK user", "expected_result": "Conversion rate shown; recipient receives equivalent GBP amount"},
                                "negative": {"test_case_id": "TC_PP_INTL_001_N", "scenario": "User sends money to a country under PayPal sanctions", "expected_result": "Error: PayPal services are not available in the recipient's country"},
                                "edge": {"test_case_id": "TC_PP_INTL_001_E", "scenario": "User sends money and the exchange rate changes between initiation and processing", "expected_result": "Rate locked at the time of confirmation; no additional charge applied"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "PayPal Checkout Integration",
                "stories": [
                    {
                        "story": "One-Touch Checkout",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a user shopping on a merchant website with PayPal One-Touch enabled, When they select PayPal at checkout, Then the payment is processed without re-entering credentials.",
                                "positive": {"test_case_id": "TC_PP_OT_001_P", "scenario": "User with One-Touch enabled checks out on a merchant site", "expected_result": "Payment completed instantly without login prompt"},
                                "negative": {"test_case_id": "TC_PP_OT_001_N", "scenario": "User with One-Touch disabled selects PayPal at checkout", "expected_result": "Redirected to PayPal login page to authenticate"},
                                "edge": {"test_case_id": "TC_PP_OT_001_E", "scenario": "User's One-Touch session has expired (6 months inactive)", "expected_result": "Re-authentication required; prompt to re-enable One-Touch after login"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "PayPal Account Security & Verification",
        "features": [
            {
                "feature": "Two-Factor Authentication",
                "stories": [
                    {
                        "story": "2FA Setup & Management",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a PayPal user, When they enable two-factor authentication in security settings, Then they must enter a verification code from their authenticator app or SMS on each login.",
                                "positive": {"test_case_id": "TC_PP_2FA_001_P", "scenario": "User enables 2FA with Google Authenticator and logs in", "expected_result": "Login requires 6-digit code from authenticator app; access granted after correct code"},
                                "negative": {"test_case_id": "TC_PP_2FA_001_N", "scenario": "User enters an incorrect 2FA code", "expected_result": "Error: Invalid verification code. Please try again"},
                                "edge": {"test_case_id": "TC_PP_2FA_001_E", "scenario": "User loses access to their authenticator device", "expected_result": "Backup recovery codes or SMS fallback offered to regain account access"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Dispute Resolution Center",
                "stories": [
                    {
                        "story": "Filing a Buyer Dispute",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a PayPal buyer who has not received their item, When they file a dispute within the 180-day window, Then the dispute is opened and the seller is notified to respond.",
                                "positive": {"test_case_id": "TC_PP_DISP_001_P", "scenario": "Buyer files 'Item Not Received' dispute 30 days after purchase", "expected_result": "Dispute opened; seller notified with 10 days to respond"},
                                "negative": {"test_case_id": "TC_PP_DISP_001_N", "scenario": "Buyer tries to file a dispute 200 days after purchase", "expected_result": "Error: Dispute window of 180 days has expired for this transaction"},
                                "edge": {"test_case_id": "TC_PP_DISP_001_E", "scenario": "Buyer files dispute on the 180th day just before midnight", "expected_result": "Dispute accepted at the boundary; seller notified to respond"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 7. SLACK
# ============================================================
WEBSITES["Slack"] = [
    {
        "epic": "Slack Workspace Communication",
        "features": [
            {
                "feature": "Channel Management",
                "stories": [
                    {
                        "story": "Creating Public & Private Channels",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Slack workspace member, When they create a new public channel with a unique name, Then the channel is created and visible to all workspace members.",
                                "positive": {"test_case_id": "TC_SL_CH_001_P", "scenario": "User creates a public channel named '#project-alpha'", "expected_result": "Channel created, visible in channel list to all workspace members"},
                                "negative": {"test_case_id": "TC_SL_CH_001_N", "scenario": "User creates a channel with a name that already exists", "expected_result": "Error: A channel with this name already exists"},
                                "edge": {"test_case_id": "TC_SL_CH_001_E", "scenario": "User creates a channel with the maximum 80-character name limit", "expected_result": "Channel created with full 80-character name; displays with truncation in sidebar"}
                            },
                            {
                                "ac": "Given a Slack workspace admin, When they archive an inactive channel, Then the channel is removed from active lists but its message history is preserved.",
                                "positive": {"test_case_id": "TC_SL_CH_002_P", "scenario": "Admin archives a channel with 6 months of inactivity", "expected_result": "Channel archived; history preserved; members notified"},
                                "negative": {"test_case_id": "TC_SL_CH_002_N", "scenario": "Non-admin user tries to archive a channel", "expected_result": "Error: Only workspace admins can archive channels"},
                                "edge": {"test_case_id": "TC_SL_CH_002_E", "scenario": "Admin archives the #general channel", "expected_result": "Error: The #general channel cannot be archived"}
                            },
                        ]
                    },
                    {
                        "story": "Channel Topic & Description",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Slack channel member, When they set or update the channel topic, Then the topic is displayed at the top of the channel for all members.",
                                "positive": {"test_case_id": "TC_SL_TOP_001_P", "scenario": "User sets the channel topic to 'Sprint 23 Planning'", "expected_result": "Topic displayed at top of channel; update notification in channel"},
                                "negative": {"test_case_id": "TC_SL_TOP_001_N", "scenario": "User tries to set a topic exceeding the 250-character limit", "expected_result": "Error: Topic cannot exceed 250 characters"},
                                "edge": {"test_case_id": "TC_SL_TOP_001_E", "scenario": "User sets a topic with only emoji characters", "expected_result": "Emoji-only topic saved and displayed correctly at the top of the channel"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Direct Messaging",
                "stories": [
                    {
                        "story": "One-on-One Direct Messages",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Slack user, When they send a direct message to another workspace member, Then the message is delivered in real-time and a notification is sent to the recipient.",
                                "positive": {"test_case_id": "TC_SL_DM_001_P", "scenario": "User sends a text message to a colleague", "expected_result": "Message delivered instantly; recipient gets push/desktop notification"},
                                "negative": {"test_case_id": "TC_SL_DM_001_N", "scenario": "User tries to DM a deactivated workspace member", "expected_result": "Error: This user has been deactivated and cannot receive messages"},
                                "edge": {"test_case_id": "TC_SL_DM_001_E", "scenario": "User sends a DM to someone in Do Not Disturb mode", "expected_result": "Message delivered but notification suppressed until DND period ends"}
                            },
                        ]
                    },
                    {
                        "story": "Group Direct Messages",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Slack user, When they create a group DM with up to 8 members, Then all members can communicate in the shared conversation thread.",
                                "positive": {"test_case_id": "TC_SL_GDM_001_P", "scenario": "User creates a group DM with 5 colleagues", "expected_result": "Group DM created; all 5 members can send and receive messages"},
                                "negative": {"test_case_id": "TC_SL_GDM_001_N", "scenario": "User tries to create a group DM with 10 members", "expected_result": "Error: Group DMs are limited to 9 members. Create a channel for larger groups"},
                                "edge": {"test_case_id": "TC_SL_GDM_001_E", "scenario": "User creates a group DM and one member immediately leaves", "expected_result": "Group DM continues for remaining members; departed member no longer receives messages"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Slack Huddles",
                "stories": [
                    {
                        "story": "Starting an Audio Huddle",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Slack user in a channel, When they start a huddle, Then an audio call is initiated and other channel members can join.",
                                "positive": {"test_case_id": "TC_SL_HUD_001_P", "scenario": "User starts a huddle in #engineering channel", "expected_result": "Huddle started; other channel members see join indicator and can drop in"},
                                "negative": {"test_case_id": "TC_SL_HUD_001_N", "scenario": "User on Slack Free plan tries to start a huddle with screen sharing", "expected_result": "Error: Screen sharing in huddles requires a paid Slack plan"},
                                "edge": {"test_case_id": "TC_SL_HUD_001_E", "scenario": "50 members try to join the same huddle simultaneously", "expected_result": "Huddle supports up to 50 participants; 51st member gets 'Huddle is full' message"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Slack App Integrations & Workflows",
        "features": [
            {
                "feature": "App Installation & Management",
                "stories": [
                    {
                        "story": "Installing Third-Party Apps",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Slack workspace admin, When they install a third-party app from the Slack App Directory, Then the app is added to the workspace and configured with the requested permissions.",
                                "positive": {"test_case_id": "TC_SL_APP_001_P", "scenario": "Admin installs the Jira Cloud app from the directory", "expected_result": "Jira app installed; permissions granted; setup wizard launched"},
                                "negative": {"test_case_id": "TC_SL_APP_001_N", "scenario": "Non-admin user tries to install an app when admin approval is required", "expected_result": "Request sent to admin for approval; app not installed until approved"},
                                "edge": {"test_case_id": "TC_SL_APP_001_E", "scenario": "Admin installs an app that conflicts with an existing integration", "expected_result": "Warning: This app may conflict with existing integration. Proceed with installation?"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Slack Workflow Builder",
                "stories": [
                    {
                        "story": "Creating Automated Workflows",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Slack user, When they create a workflow with a trigger and actions using Workflow Builder, Then the workflow runs automatically when the trigger condition is met.",
                                "positive": {"test_case_id": "TC_SL_WF_001_P", "scenario": "User creates a workflow: 'When new member joins #welcome, send a greeting message'", "expected_result": "Workflow created; greeting message auto-sent when a new member joins"},
                                "negative": {"test_case_id": "TC_SL_WF_001_N", "scenario": "User creates a workflow without defining a trigger", "expected_result": "Error: A trigger is required to create a workflow"},
                                "edge": {"test_case_id": "TC_SL_WF_001_E", "scenario": "User creates a workflow that triggers another workflow in a loop", "expected_result": "Warning: Circular workflow detected. Maximum of 3 chained workflow executions enforced"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 8. PINTEREST
# ============================================================
WEBSITES["Pinterest"] = [
    {
        "epic": "Pinterest Content Discovery & Browsing",
        "features": [
            {
                "feature": "Visual Search & Exploration",
                "stories": [
                    {
                        "story": "Image-Based Visual Search",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Pinterest user, When they use the camera or upload an image for visual search, Then visually similar pins and products are displayed.",
                                "positive": {"test_case_id": "TC_PIN_VS_001_P", "scenario": "User uploads a photo of a blue couch", "expected_result": "Similar blue couch pins and shoppable products displayed"},
                                "negative": {"test_case_id": "TC_PIN_VS_001_N", "scenario": "User uploads a completely blank or corrupted image", "expected_result": "Error: Unable to process this image. Please try a different photo"},
                                "edge": {"test_case_id": "TC_PIN_VS_001_E", "scenario": "User uploads an image with multiple distinct objects", "expected_result": "Crop selection tool shown to let user focus on a specific area of the image"}
                            },
                        ]
                    },
                    {
                        "story": "Keyword Search with Filters",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Pinterest user, When they search for a keyword and apply color, style, or source filters, Then filtered results are displayed.",
                                "positive": {"test_case_id": "TC_PIN_KS_001_P", "scenario": "User searches 'minimalist bedroom' with 'White' color filter", "expected_result": "White-themed minimalist bedroom pins displayed"},
                                "negative": {"test_case_id": "TC_PIN_KS_001_N", "scenario": "User enters a search query with only special characters", "expected_result": "Message: No results found. Try different keywords"},
                                "edge": {"test_case_id": "TC_PIN_KS_001_E", "scenario": "User searches a term that returns over 1 million results", "expected_result": "Results paginated; most relevant pins shown first with infinite scroll"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Home Feed Personalization",
                "stories": [
                    {
                        "story": "Interest-Based Feed Customization",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a new Pinterest user, When they select their interests during onboarding, Then their home feed is populated with pins matching selected interests.",
                                "positive": {"test_case_id": "TC_PIN_FEED_001_P", "scenario": "User selects 'Home Decor', 'Travel', and 'Recipes' as interests", "expected_result": "Home feed shows pins from all three selected interest categories"},
                                "negative": {"test_case_id": "TC_PIN_FEED_001_N", "scenario": "User skips interest selection during onboarding", "expected_result": "Generic trending pins displayed; periodic prompt to select interests"},
                                "edge": {"test_case_id": "TC_PIN_FEED_001_E", "scenario": "User selects all 30+ available interest categories", "expected_result": "Feed shows a diverse mix from all categories with equal initial weighting"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Pinterest Board & Pin Management",
        "features": [
            {
                "feature": "Board Creation & Organization",
                "stories": [
                    {
                        "story": "Creating and Managing Boards",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Pinterest user, When they create a new board with a name and optional description, Then the board is created and available for saving pins.",
                                "positive": {"test_case_id": "TC_PIN_BRD_001_P", "scenario": "User creates a board named 'Dream Kitchen Ideas'", "expected_result": "Board created and appears in user's profile board list"},
                                "negative": {"test_case_id": "TC_PIN_BRD_001_N", "scenario": "User tries to create a board with an empty name", "expected_result": "Error: Board name is required"},
                                "edge": {"test_case_id": "TC_PIN_BRD_001_E", "scenario": "User creates their 501st board", "expected_result": "Board created; Pinterest allows up to 2000 boards per account"}
                            },
                            {
                                "ac": "Given a Pinterest user, When they create a secret board, Then the board and its pins are visible only to the creator and invited collaborators.",
                                "positive": {"test_case_id": "TC_PIN_BRD_002_P", "scenario": "User creates a secret board and saves pins to it", "expected_result": "Board and pins visible only to the creator in their profile"},
                                "negative": {"test_case_id": "TC_PIN_BRD_002_N", "scenario": "Non-collaborator tries to access a secret board via direct URL", "expected_result": "Error: This board is private and not accessible"},
                                "edge": {"test_case_id": "TC_PIN_BRD_002_E", "scenario": "User converts a public board with 500 pins to secret", "expected_result": "Board and all 500 pins become private; pins removed from public search results"}
                            },
                        ]
                    },
                    {
                        "story": "Board Sections",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Pinterest user with a board, When they create sections within the board, Then pins can be organized into specific sections for better categorization.",
                                "positive": {"test_case_id": "TC_PIN_SEC_001_P", "scenario": "User creates 'Appetizers' and 'Desserts' sections in a 'Recipes' board", "expected_result": "Sections created; user can save pins into specific sections"},
                                "negative": {"test_case_id": "TC_PIN_SEC_001_N", "scenario": "User tries to create a section with a duplicate name in the same board", "expected_result": "Error: A section with this name already exists in this board"},
                                "edge": {"test_case_id": "TC_PIN_SEC_001_E", "scenario": "User moves all pins from one section to another section", "expected_result": "All pins moved; original section remains empty but is not auto-deleted"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Pin Creation & Sharing",
                "stories": [
                    {
                        "story": "Creating a New Pin",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Pinterest user, When they create a pin by uploading an image and adding a title, description, and destination link, Then the pin is published and visible to others.",
                                "positive": {"test_case_id": "TC_PIN_CRT_001_P", "scenario": "User creates a pin with a high-res image, title, and link", "expected_result": "Pin published and appears in relevant search results"},
                                "negative": {"test_case_id": "TC_PIN_CRT_001_N", "scenario": "User tries to create a pin without uploading an image", "expected_result": "Error: An image is required to create a pin"},
                                "edge": {"test_case_id": "TC_PIN_CRT_001_E", "scenario": "User uploads an image with aspect ratio outside Pinterest's 2:3 recommendation", "expected_result": "Pin created with warning that 2:3 ratio images perform best"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 9. DUOLINGO
# ============================================================
WEBSITES["Duolingo"] = [
    {
        "epic": "Duolingo Language Course & Learning",
        "features": [
            {
                "feature": "Lesson & Skill Tree",
                "stories": [
                    {
                        "story": "Starting a New Lesson",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Duolingo learner, When they tap on an unlocked lesson in the skill tree, Then the lesson starts with a mix of translation, listening, and matching exercises.",
                                "positive": {"test_case_id": "TC_DL_LES_001_P", "scenario": "User starts a new unlocked lesson in Spanish basics", "expected_result": "Lesson begins with varied exercise types: translate, listen, match"},
                                "negative": {"test_case_id": "TC_DL_LES_001_N", "scenario": "User taps on a locked lesson that requires completing previous lessons", "expected_result": "Message: Complete the previous lesson to unlock this one"},
                                "edge": {"test_case_id": "TC_DL_LES_001_E", "scenario": "User starts a lesson and immediately closes the app", "expected_result": "Progress not saved; lesson restarts from the beginning on next open"}
                            },
                            {
                                "ac": "Given a Duolingo learner completing a lesson, When they answer all questions, Then their XP is awarded and the skill progress bar updates.",
                                "positive": {"test_case_id": "TC_DL_LES_002_P", "scenario": "User completes a lesson with 100% accuracy", "expected_result": "Full XP awarded with perfect lesson bonus; skill progress bar updated"},
                                "negative": {"test_case_id": "TC_DL_LES_002_N", "scenario": "User loses all hearts mid-lesson (free tier)", "expected_result": "Lesson ended; prompt to wait for hearts to refill or watch ads"},
                                "edge": {"test_case_id": "TC_DL_LES_002_E", "scenario": "User completes a lesson during a 2x XP boost event", "expected_result": "Double XP awarded; boost countdown timer continues for remaining time"}
                            },
                        ]
                    },
                    {
                        "story": "Practice Weak Skills",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Duolingo learner, When they tap 'Practice' on a previously completed skill, Then a practice session focuses on words and grammar they got wrong previously.",
                                "positive": {"test_case_id": "TC_DL_PRAC_001_P", "scenario": "User practices a skill where they previously made errors", "expected_result": "Practice session includes previously missed words and phrases"},
                                "negative": {"test_case_id": "TC_DL_PRAC_001_N", "scenario": "User tries to practice a skill they have never attempted", "expected_result": "Error: Complete the skill at least once before practicing"},
                                "edge": {"test_case_id": "TC_DL_PRAC_001_E", "scenario": "User practices a skill with 100% historical accuracy and no weak areas", "expected_result": "General review session with random exercises from the skill"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Streaks & Daily Goals",
                "stories": [
                    {
                        "story": "Maintaining a Learning Streak",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Duolingo learner with an active streak, When they complete at least one lesson in a day, Then their streak counter increments by one day.",
                                "positive": {"test_case_id": "TC_DL_STK_001_P", "scenario": "User with a 30-day streak completes a lesson today", "expected_result": "Streak counter updates to 31 days"},
                                "negative": {"test_case_id": "TC_DL_STK_001_N", "scenario": "User misses an entire day without completing any lesson", "expected_result": "Streak resets to 0; notification sent about the broken streak"},
                                "edge": {"test_case_id": "TC_DL_STK_001_E", "scenario": "User completes a lesson at 11:59 PM and another at 12:01 AM", "expected_result": "Both days counted; streak incremented for each calendar day"}
                            },
                            {
                                "ac": "Given a Duolingo learner who has a streak freeze equipped, When they miss a day of learning, Then the streak freeze is consumed and the streak is preserved.",
                                "positive": {"test_case_id": "TC_DL_STK_002_P", "scenario": "User with streak freeze equipped misses one day", "expected_result": "Streak freeze consumed; streak maintained at current count"},
                                "negative": {"test_case_id": "TC_DL_STK_002_N", "scenario": "User without streak freeze misses a day", "expected_result": "Streak reset to 0; prompt to purchase a streak repair"},
                                "edge": {"test_case_id": "TC_DL_STK_002_E", "scenario": "User misses a day while traveling across time zones", "expected_result": "Day calculated based on user's set timezone; streak freeze used if day was missed in their timezone"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Duolingo Super (Premium) Subscription",
        "features": [
            {
                "feature": "Super Plan Features",
                "stories": [
                    {
                        "story": "Unlimited Hearts",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Duolingo Super subscriber, When they make mistakes in a lesson, Then they can continue without losing hearts or being interrupted.",
                                "positive": {"test_case_id": "TC_DL_SUP_001_P", "scenario": "Super user makes 10 mistakes in a single lesson", "expected_result": "Lesson continues without interruption; no hearts lost"},
                                "negative": {"test_case_id": "TC_DL_SUP_001_N", "scenario": "Free-tier user makes 5 mistakes (all hearts lost)", "expected_result": "Lesson interrupted; options to wait, practice for hearts, or watch ad for 1 heart"},
                                "edge": {"test_case_id": "TC_DL_SUP_001_E", "scenario": "Super subscription expires mid-lesson", "expected_result": "Current lesson continues without interruption; heart system activates for the next lesson"}
                            },
                        ]
                    },
                    {
                        "story": "Offline Lesson Access",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Duolingo Super subscriber, When they download a course for offline use, Then they can complete lessons without an internet connection.",
                                "positive": {"test_case_id": "TC_DL_OFF_001_P", "scenario": "Super user downloads Spanish course and goes offline", "expected_result": "Lessons available and completable offline; progress synced when back online"},
                                "negative": {"test_case_id": "TC_DL_OFF_001_N", "scenario": "Free-tier user attempts to download lessons for offline use", "expected_result": "Error: Offline lessons are a Super feature. Upgrade to access"},
                                "edge": {"test_case_id": "TC_DL_OFF_001_E", "scenario": "User completes 20 lessons offline and reconnects", "expected_result": "All 20 lessons of progress synced successfully; XP and streaks updated retroactively"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Duolingo Social & Gamification",
        "features": [
            {
                "feature": "Leaderboards & Leagues",
                "stories": [
                    {
                        "story": "Weekly League Competition",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Duolingo learner in a league, When the weekly league period ends, Then the top 10 learners are promoted to the next league tier.",
                                "positive": {"test_case_id": "TC_DL_LG_001_P", "scenario": "User finishes in 5th place in the Silver league", "expected_result": "User promoted to Gold league at the end of the week"},
                                "negative": {"test_case_id": "TC_DL_LG_001_N", "scenario": "User finishes in the bottom 5 of their league", "expected_result": "User demoted to the previous league tier"},
                                "edge": {"test_case_id": "TC_DL_LG_001_E", "scenario": "Two users tie for the 10th promotion spot", "expected_result": "Both users promoted; tiebreaker not applied when tied at boundary"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Friend Challenges",
                "stories": [
                    {
                        "story": "XP Challenge Between Friends",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Duolingo learner, When they challenge a friend to an XP battle, Then both users compete to earn the most XP within a set timeframe.",
                                "positive": {"test_case_id": "TC_DL_CHAL_001_P", "scenario": "User challenges a friend to a 3-day XP battle", "expected_result": "Challenge created; both users see XP comparison dashboard"},
                                "negative": {"test_case_id": "TC_DL_CHAL_001_N", "scenario": "User tries to challenge a friend who has disabled challenge requests", "expected_result": "Error: This friend is not accepting challenges"},
                                "edge": {"test_case_id": "TC_DL_CHAL_001_E", "scenario": "User challenges a friend who is learning a different language", "expected_result": "Challenge accepted; XP compared regardless of language being studied"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 10. SHOPIFY (Merchant Platform)
# ============================================================
WEBSITES["Shopify"] = [
    {
        "epic": "Shopify Store Setup & Configuration",
        "features": [
            {
                "feature": "Store Theme Customization",
                "stories": [
                    {
                        "story": "Theme Selection & Installation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant, When they select and install a theme from the Theme Store, Then the theme is applied to their storefront with default settings.",
                                "positive": {"test_case_id": "TC_SH_THM_001_P", "scenario": "Merchant installs the 'Dawn' free theme", "expected_result": "Theme installed and applied to storefront with default configuration"},
                                "negative": {"test_case_id": "TC_SH_THM_001_N", "scenario": "Merchant tries to install a premium theme without purchasing", "expected_result": "Prompt to purchase the theme before installation"},
                                "edge": {"test_case_id": "TC_SH_THM_001_E", "scenario": "Merchant installs a new theme while the store has active traffic", "expected_result": "New theme applied as draft; live store unaffected until merchant publishes the new theme"}
                            },
                        ]
                    },
                    {
                        "story": "Custom Domain Setup",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant, When they connect a custom domain to their store, Then the store is accessible via the custom domain with SSL certificate.",
                                "positive": {"test_case_id": "TC_SH_DOM_001_P", "scenario": "Merchant connects 'mystore.com' with correct DNS settings", "expected_result": "Custom domain active with SSL; store accessible at mystore.com"},
                                "negative": {"test_case_id": "TC_SH_DOM_001_N", "scenario": "Merchant enters DNS settings incorrectly", "expected_result": "Error: Domain verification failed. Please check your DNS settings"},
                                "edge": {"test_case_id": "TC_SH_DOM_001_E", "scenario": "Merchant connects a domain already pointing to another Shopify store", "expected_result": "Error: This domain is already in use by another Shopify store"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Product Catalog Management",
                "stories": [
                    {
                        "story": "Adding Products",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant, When they add a new product with title, description, images, price, and inventory count, Then the product is listed in the store and available for purchase.",
                                "positive": {"test_case_id": "TC_SH_PROD_001_P", "scenario": "Merchant adds a product with all required fields and 3 images", "expected_result": "Product published to store; visible in collection and search"},
                                "negative": {"test_case_id": "TC_SH_PROD_001_N", "scenario": "Merchant tries to add a product without a title", "expected_result": "Error: Product title is required"},
                                "edge": {"test_case_id": "TC_SH_PROD_001_E", "scenario": "Merchant adds a product with 0 inventory and 'Continue selling when out of stock' disabled", "expected_result": "Product listed as 'Sold Out'; add to cart button disabled"}
                            },
                            {
                                "ac": "Given a Shopify merchant with a product that has multiple variants, When they add size and color variants, Then each variant has its own price, SKU, and inventory tracking.",
                                "positive": {"test_case_id": "TC_SH_PROD_002_P", "scenario": "Merchant adds S, M, L size variants in Red and Blue", "expected_result": "6 variants created (S-Red, S-Blue, M-Red, M-Blue, L-Red, L-Blue) each with separate inventory"},
                                "negative": {"test_case_id": "TC_SH_PROD_002_N", "scenario": "Merchant tries to add more than 100 variants to a single product", "expected_result": "Error: Maximum of 100 variants per product reached"},
                                "edge": {"test_case_id": "TC_SH_PROD_002_E", "scenario": "Merchant adds a variant with a price of $0.00", "expected_result": "Variant created with $0.00 price; warning about free product variants"}
                            },
                        ]
                    },
                    {
                        "story": "Inventory Management",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant with low inventory on a product, When the inventory count drops below the set threshold, Then the merchant receives a low stock alert notification.",
                                "positive": {"test_case_id": "TC_SH_INV_001_P", "scenario": "Product inventory drops from 6 to 5, with threshold set at 5", "expected_result": "Low stock email alert sent to merchant"},
                                "negative": {"test_case_id": "TC_SH_INV_001_N", "scenario": "Product inventory is above the alert threshold", "expected_result": "No alert triggered; inventory status shown as 'In Stock'"},
                                "edge": {"test_case_id": "TC_SH_INV_001_E", "scenario": "Multiple variants of the same product hit low stock simultaneously", "expected_result": "Single consolidated alert listing all low-stock variants"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Shopify Order Processing & Fulfillment",
        "features": [
            {
                "feature": "Order Management",
                "stories": [
                    {
                        "story": "Processing New Orders",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant, When a customer places a new order, Then the order appears in the Orders dashboard with payment status and fulfillment status.",
                                "positive": {"test_case_id": "TC_SH_ORD_001_P", "scenario": "Customer completes checkout with credit card payment", "expected_result": "Order created with 'Paid' payment status and 'Unfulfilled' fulfillment status"},
                                "negative": {"test_case_id": "TC_SH_ORD_001_N", "scenario": "Customer's payment is declined during checkout", "expected_result": "Order not created; customer shown payment failure message"},
                                "edge": {"test_case_id": "TC_SH_ORD_001_E", "scenario": "Customer places an order and stock runs out before merchant processes it", "expected_result": "Order created with status 'Unfulfilled'; merchant sees inventory discrepancy warning"}
                            },
                        ]
                    },
                    {
                        "story": "Order Fulfillment & Shipping",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant with an unfulfilled order, When they mark the order as fulfilled and enter a tracking number, Then the customer receives a shipping confirmation email with tracking details.",
                                "positive": {"test_case_id": "TC_SH_SHIP_001_P", "scenario": "Merchant marks order as fulfilled with UPS tracking number", "expected_result": "Shipping confirmation email sent to customer with UPS tracking link"},
                                "negative": {"test_case_id": "TC_SH_SHIP_001_N", "scenario": "Merchant tries to fulfill an already fulfilled order", "expected_result": "Error: This order has already been fulfilled"},
                                "edge": {"test_case_id": "TC_SH_SHIP_001_E", "scenario": "Merchant partially fulfills an order with 3 items, shipping only 2", "expected_result": "Partial fulfillment recorded; customer notified about shipped items; 1 item remains 'Unfulfilled'"}
                            },
                        ]
                    },
                    {
                        "story": "Refunds & Returns",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant processing a return, When they issue a full refund for an order, Then the refund is processed through the original payment method and the customer is notified.",
                                "positive": {"test_case_id": "TC_SH_REF_001_P", "scenario": "Merchant issues full refund for a $50 order", "expected_result": "Refund of $50 processed to customer's original payment method; confirmation email sent"},
                                "negative": {"test_case_id": "TC_SH_REF_001_N", "scenario": "Merchant tries to refund more than the original order amount", "expected_result": "Error: Refund amount cannot exceed the original order total"},
                                "edge": {"test_case_id": "TC_SH_REF_001_E", "scenario": "Merchant issues a partial refund of $0.01 on a $100 order", "expected_result": "Partial refund of $0.01 processed; order status shows 'Partially refunded'"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Shopify Marketing & Analytics",
        "features": [
            {
                "feature": "Marketing Campaigns",
                "stories": [
                    {
                        "story": "Email Marketing Automation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant using Shopify Email, When they create an abandoned cart email automation, Then customers who abandon their carts receive a reminder email after the configured delay.",
                                "positive": {"test_case_id": "TC_SH_MKT_001_P", "scenario": "Merchant sets up 1-hour abandoned cart email automation", "expected_result": "Email sent to cart-abandoning customers after 1 hour with cart contents"},
                                "negative": {"test_case_id": "TC_SH_MKT_001_N", "scenario": "Merchant creates automation without an email template", "expected_result": "Error: Email template is required to activate the automation"},
                                "edge": {"test_case_id": "TC_SH_MKT_001_E", "scenario": "Customer abandons cart, receives email, abandons again", "expected_result": "Second abandonment email suppressed to avoid spamming; cooldown period applied"}
                            },
                        ]
                    },
                    {
                        "story": "Discount Code Creation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant, When they create a discount code with a percentage off and usage limit, Then customers can apply the code at checkout within the set constraints.",
                                "positive": {"test_case_id": "TC_SH_DISC_001_P", "scenario": "Merchant creates 'SAVE20' for 20% off with 100-use limit", "expected_result": "Discount code active; customers get 20% off when applying 'SAVE20'"},
                                "negative": {"test_case_id": "TC_SH_DISC_001_N", "scenario": "Customer applies a discount code that has exceeded its usage limit", "expected_result": "Error: This discount code has reached its usage limit"},
                                "edge": {"test_case_id": "TC_SH_DISC_001_E", "scenario": "Two customers apply the last remaining use of a discount code simultaneously", "expected_result": "First processed transaction gets the discount; second receives 'Code no longer valid' error"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Store Analytics Dashboard",
                "stories": [
                    {
                        "story": "Sales & Traffic Reports",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Shopify merchant, When they view the Analytics dashboard, Then they see total sales, sessions, conversion rate, and average order value for the selected date range.",
                                "positive": {"test_case_id": "TC_SH_ANLT_001_P", "scenario": "Merchant views analytics for the last 30 days", "expected_result": "Dashboard displays total sales, sessions, conversion rate, and AOV with trend comparisons"},
                                "negative": {"test_case_id": "TC_SH_ANLT_001_N", "scenario": "New store with no traffic or sales views analytics", "expected_result": "Empty dashboard with prompts: Share your store to start getting traffic"},
                                "edge": {"test_case_id": "TC_SH_ANLT_001_E", "scenario": "Merchant views analytics during a flash sale with 10x normal traffic", "expected_result": "Real-time data may show slight delay; analytics update within 5-minute intervals during high traffic"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 11. GITHUB
# ============================================================
WEBSITES["GitHub"] = [
    {
        "epic": "GitHub Repository Management",
        "features": [
            {
                "feature": "Repository Creation & Settings",
                "stories": [
                    {
                        "story": "Creating a New Repository",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a GitHub user, When they create a new repository with a name, visibility (public/private), and optional README, Then the repository is initialized and accessible at the generated URL.",
                                "positive": {"test_case_id": "TC_GH_REPO_001_P", "scenario": "User creates a public repo with README and .gitignore", "expected_result": "Repository created with initial commit containing README and .gitignore"},
                                "negative": {"test_case_id": "TC_GH_REPO_001_N", "scenario": "User tries to create a repo with a name that already exists in their account", "expected_result": "Error: Repository name already exists"},
                                "edge": {"test_case_id": "TC_GH_REPO_001_E", "scenario": "User creates a repo with the maximum 100-character name including special characters", "expected_result": "Repository created; special characters converted to hyphens in URL"}
                            },
                        ]
                    },
                    {
                        "story": "Branch Protection Rules",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a repository admin, When they configure branch protection rules for the main branch, Then direct pushes are blocked and pull request reviews are required.",
                                "positive": {"test_case_id": "TC_GH_BR_001_P", "scenario": "Admin sets branch protection requiring 2 reviews on main", "expected_result": "Branch protection active; direct pushes blocked; PRs require 2 approvals"},
                                "negative": {"test_case_id": "TC_GH_BR_001_N", "scenario": "Non-admin collaborator tries to modify branch protection", "expected_result": "Error: Only repository admins can modify branch protection rules"},
                                "edge": {"test_case_id": "TC_GH_BR_001_E", "scenario": "Admin enables branch protection on a branch with pending PRs", "expected_result": "Rules applied; existing pending PRs must meet new requirements before merge"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Pull Request Workflow",
                "stories": [
                    {
                        "story": "Creating a Pull Request",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a GitHub contributor, When they create a pull request from a feature branch to the main branch with a title and description, Then the PR is created and reviewers are notified.",
                                "positive": {"test_case_id": "TC_GH_PR_001_P", "scenario": "Contributor creates a PR with title, description, and assigns reviewers", "expected_result": "PR created; assigned reviewers receive email and GitHub notifications"},
                                "negative": {"test_case_id": "TC_GH_PR_001_N", "scenario": "Contributor creates a PR from a branch with no new commits", "expected_result": "Error: There are no differences between the base and compare branches"},
                                "edge": {"test_case_id": "TC_GH_PR_001_E", "scenario": "Contributor creates a PR with merge conflicts", "expected_result": "PR created with merge conflict warning; cannot be merged until conflicts are resolved"}
                            },
                            {
                                "ac": "Given a pull request with required CI checks, When all checks pass and required reviews are approved, Then the PR becomes eligible for merging.",
                                "positive": {"test_case_id": "TC_GH_PR_002_P", "scenario": "All CI checks pass and 2 reviewers approve the PR", "expected_result": "Merge button becomes active; PR can be merged"},
                                "negative": {"test_case_id": "TC_GH_PR_002_N", "scenario": "CI checks fail on the PR", "expected_result": "Merge blocked; red indicator shows failing checks with details"},
                                "edge": {"test_case_id": "TC_GH_PR_002_E", "scenario": "Reviewer approves but new commits are pushed after approval", "expected_result": "Stale review dismissed if 'Dismiss stale reviews' is enabled; re-review required"}
                            },
                        ]
                    },
                    {
                        "story": "Code Review Comments",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a reviewer on a pull request, When they leave inline comments on specific lines of code, Then the PR author receives notifications and can reply to each comment.",
                                "positive": {"test_case_id": "TC_GH_REV_001_P", "scenario": "Reviewer leaves 3 inline comments on different files", "expected_result": "Comments visible on PR diff; author notified via email and GitHub"},
                                "negative": {"test_case_id": "TC_GH_REV_001_N", "scenario": "User without repo access tries to comment on a private repo PR", "expected_result": "Error: 404 Not Found (repo not accessible)"},
                                "edge": {"test_case_id": "TC_GH_REV_001_E", "scenario": "Reviewer comments on a line that was subsequently changed in a new commit", "expected_result": "Comment marked as 'outdated' with link to view the original context"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "GitHub Actions CI/CD",
        "features": [
            {
                "feature": "Workflow Configuration",
                "stories": [
                    {
                        "story": "Creating a CI Workflow",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a repository owner, When they add a workflow YAML file to .github/workflows/, Then the workflow is triggered based on defined events (push, PR, schedule).",
                                "positive": {"test_case_id": "TC_GH_ACT_001_P", "scenario": "Owner adds a workflow triggered on push to main", "expected_result": "Workflow runs automatically on next push to main branch"},
                                "negative": {"test_case_id": "TC_GH_ACT_001_N", "scenario": "User adds an invalid YAML file with syntax errors", "expected_result": "Workflow fails to parse; error displayed in Actions tab"},
                                "edge": {"test_case_id": "TC_GH_ACT_001_E", "scenario": "Workflow YAML references a secret that doesn't exist in repo settings", "expected_result": "Workflow runs but step using the secret fails with 'secret not found' error"}
                            },
                        ]
                    },
                    {
                        "story": "Workflow Run Management",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a GitHub user, When they view the Actions tab, Then they see a list of workflow runs with status (success, failure, in-progress) and duration.",
                                "positive": {"test_case_id": "TC_GH_ACT_002_P", "scenario": "User checks Actions tab after 5 recent pushes", "expected_result": "5 workflow runs listed with status, duration, and triggering commit"},
                                "negative": {"test_case_id": "TC_GH_ACT_002_N", "scenario": "User checks Actions tab on a repo with no workflows configured", "expected_result": "Empty state with suggestions to set up a workflow"},
                                "edge": {"test_case_id": "TC_GH_ACT_002_E", "scenario": "Running workflow takes longer than the 6-hour timeout", "expected_result": "Workflow cancelled automatically with 'timeout' status"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "GitHub Issues & Project Management",
        "features": [
            {
                "feature": "Issue Tracking",
                "stories": [
                    {
                        "story": "Creating and Managing Issues",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a GitHub user, When they create an issue with a title, description, labels, and assignees, Then the issue is created and appears in the repository's issue tracker.",
                                "positive": {"test_case_id": "TC_GH_ISS_001_P", "scenario": "User creates a bug report issue with labels and assignee", "expected_result": "Issue created with assigned labels and notified assignees"},
                                "negative": {"test_case_id": "TC_GH_ISS_001_N", "scenario": "User creates an issue without a title", "expected_result": "Error: Issue title is required"},
                                "edge": {"test_case_id": "TC_GH_ISS_001_E", "scenario": "User creates an issue in a repository where issues are disabled", "expected_result": "Error: Issues are disabled for this repository"}
                            },
                            {
                                "ac": "Given a GitHub issue, When a user links a pull request to the issue using keywords like 'closes #123', Then merging the PR automatically closes the linked issue.",
                                "positive": {"test_case_id": "TC_GH_ISS_002_P", "scenario": "PR description contains 'Closes #42' and PR is merged", "expected_result": "Issue #42 automatically closed when PR is merged"},
                                "negative": {"test_case_id": "TC_GH_ISS_002_N", "scenario": "PR mentions issue number without closing keyword", "expected_result": "Issue referenced but not auto-closed on PR merge"},
                                "edge": {"test_case_id": "TC_GH_ISS_002_E", "scenario": "PR references an issue from a different repository", "expected_result": "Cross-repo issue linked; auto-close works if user has write access to both repos"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 12. NOTION
# ============================================================
WEBSITES["Notion"] = [
    {
        "epic": "Notion Workspace & Page Management",
        "features": [
            {
                "feature": "Page Creation & Editing",
                "stories": [
                    {
                        "story": "Creating a New Page",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Notion user, When they create a new page in their workspace, Then the page is created with a blank canvas ready for content editing.",
                                "positive": {"test_case_id": "TC_NT_PAGE_001_P", "scenario": "User creates a new page under 'Projects' section", "expected_result": "Blank page created, nested under Projects, with editing cursor active"},
                                "negative": {"test_case_id": "TC_NT_PAGE_001_N", "scenario": "Guest user without edit privileges tries to create a page", "expected_result": "Error: You don't have permission to create pages in this workspace"},
                                "edge": {"test_case_id": "TC_NT_PAGE_001_E", "scenario": "User creates a page nested 20 levels deep in the sidebar", "expected_result": "Page created but breadcrumb navigation truncated for deep nesting"}
                            },
                            {
                                "ac": "Given a Notion user editing a page, When they type '/' to invoke the block menu, Then a list of available block types (text, heading, toggle, code, etc.) is displayed.",
                                "positive": {"test_case_id": "TC_NT_PAGE_002_P", "scenario": "User types '/' and selects 'Heading 2' block", "expected_result": "Heading 2 block inserted at cursor position"},
                                "negative": {"test_case_id": "TC_NT_PAGE_002_N", "scenario": "User with comment-only access tries to invoke the block menu", "expected_result": "Block menu not available; editing restricted to comments only"},
                                "edge": {"test_case_id": "TC_NT_PAGE_002_E", "scenario": "User types '/code' in a page with 10,000 existing blocks", "expected_result": "Code block inserted; slight delay due to page size but functional"}
                            },
                        ]
                    },
                    {
                        "story": "Page Templates",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Notion user, When they create a page using a template (meeting notes, project tracker, etc.), Then the page is pre-populated with the template's structure.",
                                "positive": {"test_case_id": "TC_NT_TMPL_001_P", "scenario": "User creates a page using the 'Meeting Notes' template", "expected_result": "Page created with date, attendees, agenda, and action items sections pre-filled"},
                                "negative": {"test_case_id": "TC_NT_TMPL_001_N", "scenario": "User tries to use a template from a team workspace they don't have access to", "expected_result": "Error: You don't have access to templates in this workspace"},
                                "edge": {"test_case_id": "TC_NT_TMPL_001_E", "scenario": "User duplicates a template that contains linked databases", "expected_result": "Template duplicated; linked databases reference the same source database"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Database Views",
                "stories": [
                    {
                        "story": "Creating Database Views",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Notion user with a database, When they create a new view (table, board, calendar, gallery, list), Then the data is displayed in the selected view format.",
                                "positive": {"test_case_id": "TC_NT_DB_001_P", "scenario": "User creates a Board view grouped by 'Status' property", "expected_result": "Kanban board displayed with columns for each Status value"},
                                "negative": {"test_case_id": "TC_NT_DB_001_N", "scenario": "User creates a Calendar view on a database without a date property", "expected_result": "Error: Calendar view requires at least one date property"},
                                "edge": {"test_case_id": "TC_NT_DB_001_E", "scenario": "User creates a Board view grouped by a property with 50 unique values", "expected_result": "Board created with 50 columns; horizontal scrolling enabled"}
                            },
                        ]
                    },
                    {
                        "story": "Database Filtering & Sorting",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Notion database view, When the user applies filters and sorts, Then the displayed entries are filtered and ordered accordingly.",
                                "positive": {"test_case_id": "TC_NT_DB_002_P", "scenario": "User filters tasks by 'Status = In Progress' and sorts by 'Due Date ascending'", "expected_result": "Only in-progress tasks shown, ordered by earliest due date first"},
                                "negative": {"test_case_id": "TC_NT_DB_002_N", "scenario": "User applies a filter on a property that has no matching entries", "expected_result": "Empty view with message: No results match the applied filters"},
                                "edge": {"test_case_id": "TC_NT_DB_002_E", "scenario": "User applies 10 nested filter conditions with AND/OR logic", "expected_result": "Complex filter applied successfully; results reflect all conditions"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Notion Collaboration & Sharing",
        "features": [
            {
                "feature": "Real-Time Collaboration",
                "stories": [
                    {
                        "story": "Simultaneous Editing",
                        "acceptance_criteria": [
                            {
                                "ac": "Given multiple Notion users on the same page, When they edit simultaneously, Then each user's changes are visible in real-time with colored cursors indicating who is editing.",
                                "positive": {"test_case_id": "TC_NT_COLLAB_001_P", "scenario": "3 users edit different sections of the same page simultaneously", "expected_result": "All edits visible in real-time; each user's cursor shown with their name and color"},
                                "negative": {"test_case_id": "TC_NT_COLLAB_001_N", "scenario": "Two users edit the exact same block simultaneously", "expected_result": "Last write wins for the block; no data loss, latest edit preserved"},
                                "edge": {"test_case_id": "TC_NT_COLLAB_001_E", "scenario": "User edits while offline and reconnects", "expected_result": "Offline changes synced upon reconnection; conflicts highlighted if others edited the same blocks"}
                            },
                        ]
                    },
                    {
                        "story": "Comments & Mentions",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Notion page, When a user adds a comment and mentions another user with @, Then the mentioned user receives a notification with a link to the comment.",
                                "positive": {"test_case_id": "TC_NT_CMT_001_P", "scenario": "User comments 'Please review @JohnDoe' on a page", "expected_result": "Comment added; JohnDoe receives notification with direct link to comment"},
                                "negative": {"test_case_id": "TC_NT_CMT_001_N", "scenario": "User tries to mention someone who doesn't have access to the page", "expected_result": "Warning: @JohnDoe doesn't have access to this page. Share the page first?"},
                                "edge": {"test_case_id": "TC_NT_CMT_001_E", "scenario": "User mentions 20 people in a single comment", "expected_result": "All 20 users notified; comment rendered with all mentions as clickable links"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Page Sharing & Permissions",
                "stories": [
                    {
                        "story": "Sharing Pages Externally",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Notion page owner, When they enable 'Share to Web', Then a public link is generated that allows anyone with the link to view the page.",
                                "positive": {"test_case_id": "TC_NT_SHARE_001_P", "scenario": "User enables 'Share to Web' on a project overview page", "expected_result": "Public URL generated; page viewable by anyone with the link"},
                                "negative": {"test_case_id": "TC_NT_SHARE_001_N", "scenario": "Workspace member without owner rights tries to enable web sharing", "expected_result": "Error: Only the page owner or workspace admin can share pages to the web"},
                                "edge": {"test_case_id": "TC_NT_SHARE_001_E", "scenario": "User shares a page that contains linked databases from restricted pages", "expected_result": "Shared page visible; linked database content hidden if external viewer lacks access"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 13. STRIPE
# ============================================================
WEBSITES["Stripe"] = [
    {
        "epic": "Stripe Payment Processing & Integration",
        "features": [
            {
                "feature": "Payment Intent & Checkout",
                "stories": [
                    {
                        "story": "Creating a Payment Intent",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a merchant integrated with Stripe, When they create a Payment Intent with an amount and currency, Then a client secret is returned for the frontend to complete the payment.",
                                "positive": {"test_case_id": "TC_STR_PI_001_P", "scenario": "Merchant creates a Payment Intent for $99.99 USD", "expected_result": "Payment Intent created; client secret returned for frontend confirmation"},
                                "negative": {"test_case_id": "TC_STR_PI_001_N", "scenario": "Merchant creates a Payment Intent with amount 0", "expected_result": "Error: Amount must be greater than the minimum charge amount ($0.50 USD)"},
                                "edge": {"test_case_id": "TC_STR_PI_001_E", "scenario": "Merchant creates a Payment Intent with a currency that has zero decimal places (JPY)", "expected_result": "Payment Intent created; amount interpreted as whole yen (no decimal conversion)"}
                            },
                        ]
                    },
                    {
                        "story": "Stripe Checkout Session",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a merchant, When they create a Stripe Checkout session with line items, Then a hosted checkout URL is generated for the customer to complete payment.",
                                "positive": {"test_case_id": "TC_STR_CHK_001_P", "scenario": "Merchant creates checkout session with 2 line items", "expected_result": "Checkout URL generated; customer redirected to Stripe-hosted payment page"},
                                "negative": {"test_case_id": "TC_STR_CHK_001_N", "scenario": "Merchant creates checkout session with no line items", "expected_result": "Error: At least one line item is required"},
                                "edge": {"test_case_id": "TC_STR_CHK_001_E", "scenario": "Customer abandons the checkout session after 24 hours", "expected_result": "Session expires; payment not processed; merchant can detect expired sessions via webhook"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Subscription Management",
                "stories": [
                    {
                        "story": "Creating Recurring Subscriptions",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a merchant with a subscription product, When a customer subscribes to a recurring plan, Then Stripe creates a subscription and schedules automatic billing.",
                                "positive": {"test_case_id": "TC_STR_SUB_001_P", "scenario": "Customer subscribes to a $29/month plan", "expected_result": "Subscription created; first payment charged; next billing date set to 30 days"},
                                "negative": {"test_case_id": "TC_STR_SUB_001_N", "scenario": "Customer's payment method fails during subscription creation", "expected_result": "Subscription not created; error returned: payment method declined"},
                                "edge": {"test_case_id": "TC_STR_SUB_001_E", "scenario": "Customer subscribes on the 31st of January for a monthly plan", "expected_result": "Next billing anchored to the last day of February (28th/29th)"}
                            },
                            {
                                "ac": "Given a customer with an active subscription, When they upgrade or downgrade their plan, Then the proration is calculated and applied to the next invoice.",
                                "positive": {"test_case_id": "TC_STR_SUB_002_P", "scenario": "Customer upgrades from $29/mo to $49/mo plan mid-cycle", "expected_result": "Proration calculated; difference charged immediately or on next invoice"},
                                "negative": {"test_case_id": "TC_STR_SUB_002_N", "scenario": "Customer tries to switch to a plan that no longer exists", "expected_result": "Error: The selected plan is no longer available"},
                                "edge": {"test_case_id": "TC_STR_SUB_002_E", "scenario": "Customer upgrades and immediately downgrades within the same billing hour", "expected_result": "Both prorations calculated; net effect reflected on next invoice"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Refunds & Disputes",
                "stories": [
                    {
                        "story": "Processing Refunds",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a merchant with a completed payment, When they issue a refund via the Stripe Dashboard or API, Then the refund is processed and the customer receives the refunded amount.",
                                "positive": {"test_case_id": "TC_STR_REF_001_P", "scenario": "Merchant refunds full $50 payment via Dashboard", "expected_result": "Full refund processed; customer's card credited within 5-10 business days"},
                                "negative": {"test_case_id": "TC_STR_REF_001_N", "scenario": "Merchant tries to refund a payment that was already fully refunded", "expected_result": "Error: This charge has already been fully refunded"},
                                "edge": {"test_case_id": "TC_STR_REF_001_E", "scenario": "Merchant issues a partial refund of $0.01 on a $500 charge", "expected_result": "Partial refund of $0.01 processed; charge status shows 'partially refunded'"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Stripe Dashboard & Reporting",
        "features": [
            {
                "feature": "Financial Reports",
                "stories": [
                    {
                        "story": "Revenue & Payout Reports",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Stripe merchant, When they view the financial reports in the Dashboard, Then they see gross revenue, net revenue, fees, refunds, and payouts for the selected period.",
                                "positive": {"test_case_id": "TC_STR_RPT_001_P", "scenario": "Merchant views financial summary for the last month", "expected_result": "Report shows gross revenue, Stripe fees, refunds, and net payout amounts"},
                                "negative": {"test_case_id": "TC_STR_RPT_001_N", "scenario": "New merchant with no transactions views reports", "expected_result": "Empty report with message: No transactions found for the selected period"},
                                "edge": {"test_case_id": "TC_STR_RPT_001_E", "scenario": "Merchant requests a report spanning 3 years of transaction data", "expected_result": "Report generated with monthly aggregation; download available as CSV for detailed analysis"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 14. CANVA
# ============================================================
WEBSITES["Canva"] = [
    {
        "epic": "Canva Design Creation & Editing",
        "features": [
            {
                "feature": "Template Library & Selection",
                "stories": [
                    {
                        "story": "Browsing Design Templates",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Canva user, When they search for a design template by keyword and category, Then matching templates are displayed with preview thumbnails.",
                                "positive": {"test_case_id": "TC_CV_TMPL_001_P", "scenario": "User searches 'Instagram post birthday' templates", "expected_result": "Birthday-themed Instagram post templates displayed with previews"},
                                "negative": {"test_case_id": "TC_CV_TMPL_001_N", "scenario": "User searches for a template with a nonexistent category", "expected_result": "Message: No templates found. Try different keywords"},
                                "edge": {"test_case_id": "TC_CV_TMPL_001_E", "scenario": "User searches for templates in a language different from their account language", "expected_result": "Templates shown in searched language with option to translate content"}
                            },
                            {
                                "ac": "Given a Canva user browsing templates, When they select a template, Then the template opens in the editor with all elements editable.",
                                "positive": {"test_case_id": "TC_CV_TMPL_002_P", "scenario": "User selects a social media template and customizes text", "expected_result": "Template loaded in editor; text, images, and colors all editable"},
                                "negative": {"test_case_id": "TC_CV_TMPL_002_N", "scenario": "Free user selects a template marked as 'Canva Pro'", "expected_result": "Template opens with watermark; prompt to upgrade to remove watermark"},
                                "edge": {"test_case_id": "TC_CV_TMPL_002_E", "scenario": "User selects a template with over 50 layers and elements", "expected_result": "Template loads with slight delay; all layers accessible in the layers panel"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Design Editor Tools",
                "stories": [
                    {
                        "story": "Image Upload & Manipulation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Canva user in the editor, When they upload an image from their device, Then the image is added to their uploads library and can be dragged onto the canvas.",
                                "positive": {"test_case_id": "TC_CV_IMG_001_P", "scenario": "User uploads a 5MB JPEG image", "expected_result": "Image uploaded to library and available for use on canvas"},
                                "negative": {"test_case_id": "TC_CV_IMG_001_N", "scenario": "User tries to upload a file exceeding the 25MB limit", "expected_result": "Error: File size exceeds the 25MB upload limit"},
                                "edge": {"test_case_id": "TC_CV_IMG_001_E", "scenario": "User uploads a WebP image format", "expected_result": "Image uploaded and converted for canvas compatibility"}
                            },
                        ]
                    },
                    {
                        "story": "Background Remover",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Canva Pro user in the editor, When they select an image and click 'Background Remover', Then the background is automatically removed from the image.",
                                "positive": {"test_case_id": "TC_CV_BGR_001_P", "scenario": "User applies Background Remover on a portrait photo", "expected_result": "Background removed cleanly; subject isolated with transparent background"},
                                "negative": {"test_case_id": "TC_CV_BGR_001_N", "scenario": "Free user tries to use Background Remover", "expected_result": "Error: Background Remover is a Canva Pro feature"},
                                "edge": {"test_case_id": "TC_CV_BGR_001_E", "scenario": "User applies Background Remover on an image with a complex background and multiple subjects", "expected_result": "Best-effort removal performed; manual eraser tool available for fine-tuning edges"}
                            },
                        ]
                    },
                    {
                        "story": "Text Editing & Typography",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Canva user in the editor, When they add a text box and select a font, size, and color, Then the text is rendered on the canvas with the chosen styling.",
                                "positive": {"test_case_id": "TC_CV_TXT_001_P", "scenario": "User adds a heading text box with 'Montserrat' font at 48px", "expected_result": "Text rendered on canvas with Montserrat font at 48px"},
                                "negative": {"test_case_id": "TC_CV_TXT_001_N", "scenario": "User tries to set font size to 0", "expected_result": "Error: Font size must be at least 1"},
                                "edge": {"test_case_id": "TC_CV_TXT_001_E", "scenario": "User types text in a right-to-left language (Arabic/Hebrew)", "expected_result": "Text direction automatically switches to RTL; alignment options adjusted"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Canva Collaboration & Team Features",
        "features": [
            {
                "feature": "Team Collaboration on Designs",
                "stories": [
                    {
                        "story": "Real-Time Design Collaboration",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Canva user, When they share a design with team members with edit access, Then all members can edit the design simultaneously with visible cursors.",
                                "positive": {"test_case_id": "TC_CV_TEAM_001_P", "scenario": "User shares design with 3 team members who open it simultaneously", "expected_result": "All 4 users can edit; colored cursors show each person's activity"},
                                "negative": {"test_case_id": "TC_CV_TEAM_001_N", "scenario": "User shares design with 'View only' permission and member tries to edit", "expected_result": "Editing tools disabled; message: You have view-only access to this design"},
                                "edge": {"test_case_id": "TC_CV_TEAM_001_E", "scenario": "Two users move the same element at the same time", "expected_result": "Last action takes precedence; brief visual conflict resolved automatically"}
                            },
                        ]
                    },
                    {
                        "story": "Brand Kit Management",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Canva Pro team admin, When they upload brand colors, fonts, and logos to the Brand Kit, Then all team members can access these brand assets while designing.",
                                "positive": {"test_case_id": "TC_CV_BRAND_001_P", "scenario": "Admin uploads company logo and sets brand colors in Brand Kit", "expected_result": "Brand assets available to all team members in the editor sidebar"},
                                "negative": {"test_case_id": "TC_CV_BRAND_001_N", "scenario": "Free plan user tries to create a Brand Kit", "expected_result": "Error: Brand Kit is available on Canva Pro and Team plans"},
                                "edge": {"test_case_id": "TC_CV_BRAND_001_E", "scenario": "Admin updates brand colors while team member is mid-design", "expected_result": "Updated colors available on next editor refresh; current design retains old colors until manually changed"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Design Export & Download",
                "stories": [
                    {
                        "story": "Downloading Designs",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Canva user with a completed design, When they download in a selected format (PNG, JPG, PDF, SVG, MP4), Then the file is exported in the chosen format and quality.",
                                "positive": {"test_case_id": "TC_CV_DL_001_P", "scenario": "User downloads a poster design as high-quality PDF", "expected_result": "PDF file downloaded with print-quality resolution (300 DPI)"},
                                "negative": {"test_case_id": "TC_CV_DL_001_N", "scenario": "Free user tries to download as SVG format", "expected_result": "Error: SVG export is a Canva Pro feature"},
                                "edge": {"test_case_id": "TC_CV_DL_001_E", "scenario": "User downloads a multi-page design with 100 pages as PDF", "expected_result": "Large PDF generated; download may take longer; progress bar shown"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 15. ETSY
# ============================================================
WEBSITES["Etsy"] = [
    {
        "epic": "Etsy Buyer Shopping Experience",
        "features": [
            {
                "feature": "Product Search & Discovery",
                "stories": [
                    {
                        "story": "Searching for Handmade Products",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Etsy buyer, When they search for a product by keyword, Then relevant handmade, vintage, and custom items are displayed sorted by relevance.",
                                "positive": {"test_case_id": "TC_ET_SRCH_001_P", "scenario": "User searches for 'handmade leather wallet'", "expected_result": "Relevant leather wallet listings displayed sorted by relevance with images and prices"},
                                "negative": {"test_case_id": "TC_ET_SRCH_001_N", "scenario": "User searches with a query matching no listings", "expected_result": "Message: No results found for your search. Try different keywords"},
                                "edge": {"test_case_id": "TC_ET_SRCH_001_E", "scenario": "User searches for a very common term like 'gift' with millions of results", "expected_result": "Top results shown with category refinement suggestions and filters"}
                            },
                        ]
                    },
                    {
                        "story": "Wishlists & Favorites",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Etsy buyer, When they click the heart icon on a listing, Then the item is added to their Favorites list for future reference.",
                                "positive": {"test_case_id": "TC_ET_FAV_001_P", "scenario": "Logged-in user favorites a handmade necklace listing", "expected_result": "Item added to Favorites; heart icon turns solid; item appears in Favorites page"},
                                "negative": {"test_case_id": "TC_ET_FAV_001_N", "scenario": "Guest user (not logged in) tries to favorite an item", "expected_result": "Prompt to log in or create an account to save favorites"},
                                "edge": {"test_case_id": "TC_ET_FAV_001_E", "scenario": "User favorites an item that the seller subsequently delists", "expected_result": "Item marked as 'No longer available' in the user's Favorites list"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Order & Checkout",
                "stories": [
                    {
                        "story": "Cart & Checkout Process",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Etsy buyer with items in their cart from multiple sellers, When they proceed to checkout, Then the order is grouped by seller with individual shipping costs displayed.",
                                "positive": {"test_case_id": "TC_ET_CART_001_P", "scenario": "User checks out with items from 3 different sellers", "expected_result": "Checkout shows 3 order groups with per-seller shipping costs and totals"},
                                "negative": {"test_case_id": "TC_ET_CART_001_N", "scenario": "User proceeds to checkout with an empty cart", "expected_result": "Message: Your cart is empty. Start shopping to add items"},
                                "edge": {"test_case_id": "TC_ET_CART_001_E", "scenario": "User has a cart item whose price changed since it was added", "expected_result": "Updated price reflected in cart; notification about price change shown"}
                            },
                            {
                                "ac": "Given an Etsy buyer purchasing a customizable item, When they enter personalization details during checkout, Then the seller receives the custom instructions with the order.",
                                "positive": {"test_case_id": "TC_ET_CUST_001_P", "scenario": "User orders a personalized mug with custom name engraving", "expected_result": "Order placed with personalization details visible to the seller"},
                                "negative": {"test_case_id": "TC_ET_CUST_001_N", "scenario": "User tries to checkout a personalized item without filling required personalization fields", "expected_result": "Error: Personalization is required for this item. Please fill in the details"},
                                "edge": {"test_case_id": "TC_ET_CUST_001_E", "scenario": "User enters personalization text with emojis and special characters", "expected_result": "Seller notified; warning that some characters may not be reproducible in the product"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Etsy Seller Shop Management",
        "features": [
            {
                "feature": "Listing Management",
                "stories": [
                    {
                        "story": "Creating a Product Listing",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Etsy seller, When they create a new listing with photos, title, description, price, and shipping info, Then the listing is published to their shop and appears in search results.",
                                "positive": {"test_case_id": "TC_ET_LIST_001_P", "scenario": "Seller creates a listing with 10 photos and all required fields", "expected_result": "Listing published; appears in relevant search results within minutes"},
                                "negative": {"test_case_id": "TC_ET_LIST_001_N", "scenario": "Seller creates a listing without uploading any photos", "expected_result": "Error: At least one photo is required to publish a listing"},
                                "edge": {"test_case_id": "TC_ET_LIST_001_E", "scenario": "Seller creates a listing with the maximum 10 photos all at 20MB each", "expected_result": "Photos compressed and optimized; listing created with slight processing delay"}
                            },
                        ]
                    },
                    {
                        "story": "Listing Renewal & Deactivation",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Etsy seller with listings about to expire, When the 4-month listing period ends, Then the listing is auto-renewed if auto-renewal is enabled, with a $0.20 fee charged.",
                                "positive": {"test_case_id": "TC_ET_RENEW_001_P", "scenario": "Listing with auto-renewal enabled reaches expiry date", "expected_result": "Listing auto-renewed; $0.20 fee charged to seller's payment account"},
                                "negative": {"test_case_id": "TC_ET_RENEW_001_N", "scenario": "Listing with auto-renewal disabled reaches expiry date", "expected_result": "Listing deactivated; removed from search results until manually renewed"},
                                "edge": {"test_case_id": "TC_ET_RENEW_001_E", "scenario": "Seller's payment method fails during auto-renewal charge", "expected_result": "Listing deactivated; seller notified to update payment to reactivate"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Seller Analytics & Stats",
                "stories": [
                    {
                        "story": "Shop Statistics Dashboard",
                        "acceptance_criteria": [
                            {
                                "ac": "Given an Etsy seller, When they view their Shop Stats, Then they see visits, orders, revenue, and conversion rate for the selected time period.",
                                "positive": {"test_case_id": "TC_ET_STAT_001_P", "scenario": "Seller views stats for the last 30 days", "expected_result": "Dashboard shows visits, orders, revenue, conversion rate with trend graphs"},
                                "negative": {"test_case_id": "TC_ET_STAT_001_N", "scenario": "New seller with no activity views stats", "expected_result": "Empty dashboard with tips: Add listings and share your shop to get traffic"},
                                "edge": {"test_case_id": "TC_ET_STAT_001_E", "scenario": "Seller views stats during a viral spike driving 100x normal traffic", "expected_result": "Stats update in near-real-time; slight data delay during high-traffic periods"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 16. ZOOM
# ============================================================
WEBSITES["Zoom"] = [
    {
        "epic": "Zoom Video Conferencing",
        "features": [
            {
                "feature": "Meeting Scheduling & Management",
                "stories": [
                    {
                        "story": "Scheduling a Meeting",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zoom user, When they schedule a meeting with a date, time, duration, and optional password, Then the meeting is created and a join link is generated.",
                                "positive": {"test_case_id": "TC_ZM_SCHED_001_P", "scenario": "User schedules a meeting for tomorrow at 2 PM for 1 hour", "expected_result": "Meeting created; join link generated; calendar invite option available"},
                                "negative": {"test_case_id": "TC_ZM_SCHED_001_N", "scenario": "User schedules a meeting for a date in the past", "expected_result": "Error: Meeting date must be in the future"},
                                "edge": {"test_case_id": "TC_ZM_SCHED_001_E", "scenario": "User schedules a recurring meeting for 365 days", "expected_result": "Recurring meeting series created; single join link valid for all occurrences"}
                            },
                            {
                                "ac": "Given a Zoom meeting host, When they enable the waiting room feature, Then participants must wait for the host to admit them before joining.",
                                "positive": {"test_case_id": "TC_ZM_WAIT_001_P", "scenario": "Host enables waiting room; participant joins the meeting", "expected_result": "Participant placed in waiting room; host sees admit/deny notification"},
                                "negative": {"test_case_id": "TC_ZM_WAIT_001_N", "scenario": "Host disables waiting room and participant joins", "expected_result": "Participant joins directly without waiting"},
                                "edge": {"test_case_id": "TC_ZM_WAIT_001_E", "scenario": "50 participants join the waiting room before host arrives", "expected_result": "All 50 queued in waiting room; host can admit all at once or individually"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "In-Meeting Features",
                "stories": [
                    {
                        "story": "Screen Sharing",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zoom meeting participant, When they share their screen, Then all other participants can see the shared screen content in real-time.",
                                "positive": {"test_case_id": "TC_ZM_SCR_001_P", "scenario": "Participant shares their entire desktop screen", "expected_result": "Desktop visible to all meeting participants in real-time"},
                                "negative": {"test_case_id": "TC_ZM_SCR_001_N", "scenario": "Participant tries to share screen but host has restricted sharing to host-only", "expected_result": "Error: Screen sharing is currently restricted to the host"},
                                "edge": {"test_case_id": "TC_ZM_SCR_001_E", "scenario": "Participant shares screen while on a low-bandwidth connection", "expected_result": "Screen shared at reduced quality; frame rate lowered to maintain connectivity"}
                            },
                        ]
                    },
                    {
                        "story": "Breakout Rooms",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zoom meeting host, When they create breakout rooms and assign participants, Then participants are moved to their assigned breakout rooms.",
                                "positive": {"test_case_id": "TC_ZM_BRK_001_P", "scenario": "Host creates 5 breakout rooms and assigns 4 participants each", "expected_result": "20 participants distributed into 5 rooms; each room has independent audio/video"},
                                "negative": {"test_case_id": "TC_ZM_BRK_001_N", "scenario": "Free plan user tries to create breakout rooms", "expected_result": "Error: Breakout rooms require a Zoom Pro plan or higher"},
                                "edge": {"test_case_id": "TC_ZM_BRK_001_E", "scenario": "Host closes breakout rooms while participants are actively presenting", "expected_result": "60-second countdown shown to breakout participants; auto-return to main room after countdown"}
                            },
                        ]
                    },
                    {
                        "story": "Meeting Recording",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zoom meeting host, When they start recording the meeting, Then the meeting audio and video are captured and saved either locally or to the cloud.",
                                "positive": {"test_case_id": "TC_ZM_REC_001_P", "scenario": "Host starts cloud recording during a meeting", "expected_result": "Recording indicator shown to all; meeting saved to Zoom cloud after meeting ends"},
                                "negative": {"test_case_id": "TC_ZM_REC_001_N", "scenario": "Participant without recording permission tries to record", "expected_result": "Error: Only the host can start recording. Request permission from the host"},
                                "edge": {"test_case_id": "TC_ZM_REC_001_E", "scenario": "Host records a 5-hour meeting exceeding cloud storage quota", "expected_result": "Recording stops when quota is reached; notification sent about storage limit"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Zoom Team Chat & Messaging",
        "features": [
            {
                "feature": "Chat Channels",
                "stories": [
                    {
                        "story": "Creating Chat Channels",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Zoom user, When they create a new chat channel with a name and invite members, Then the channel is created and all invited members can send messages.",
                                "positive": {"test_case_id": "TC_ZM_CHAT_001_P", "scenario": "User creates 'Design Team' channel and adds 8 members", "expected_result": "Channel created; all 8 members can send and receive messages"},
                                "negative": {"test_case_id": "TC_ZM_CHAT_001_N", "scenario": "User creates a channel with a blank name", "expected_result": "Error: Channel name is required"},
                                "edge": {"test_case_id": "TC_ZM_CHAT_001_E", "scenario": "User creates a channel and adds a member from an external organization", "expected_result": "External member added with 'External' badge; compliance warning shown if org policy restricts external chat"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 17. MEDIUM
# ============================================================
WEBSITES["Medium"] = [
    {
        "epic": "Medium Reading & Content Discovery",
        "features": [
            {
                "feature": "Article Discovery & Feed",
                "stories": [
                    {
                        "story": "Personalized Reading Feed",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Medium reader, When they visit the homepage, Then articles are displayed based on their followed topics, authors, and reading history.",
                                "positive": {"test_case_id": "TC_MD_FEED_001_P", "scenario": "User who follows 'Technology' and 'Design' visits homepage", "expected_result": "Feed shows articles from Technology and Design topics mixed with trending content"},
                                "negative": {"test_case_id": "TC_MD_FEED_001_N", "scenario": "New user with no followed topics visits homepage", "expected_result": "Generic trending and popular articles shown with 'Customize your feed' prompt"},
                                "edge": {"test_case_id": "TC_MD_FEED_001_E", "scenario": "User follows 50 topics and 200 authors", "expected_result": "Feed algorithmically balances content from all sources, prioritizing most-engaged topics"}
                            },
                        ]
                    },
                    {
                        "story": "Article Reading & Engagement",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Medium reader, When they clap for an article (up to 50 claps), Then the clap count is updated and the author is notified.",
                                "positive": {"test_case_id": "TC_MD_CLAP_001_P", "scenario": "User gives 10 claps to a well-written article", "expected_result": "Clap count incremented by 10; author receives notification of claps"},
                                "negative": {"test_case_id": "TC_MD_CLAP_001_N", "scenario": "User tries to give more than 50 claps to a single article", "expected_result": "Clap button becomes inactive after 50 claps; tooltip shows maximum reached"},
                                "edge": {"test_case_id": "TC_MD_CLAP_001_E", "scenario": "User rapidly clicks clap button 50 times within 1 second", "expected_result": "All 50 claps registered; animation plays smoothly without duplicates"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Medium Writing & Publishing",
        "features": [
            {
                "feature": "Article Editor",
                "stories": [
                    {
                        "story": "Writing & Formatting Articles",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Medium writer, When they create a new story in the editor, Then they can add text, images, embeds, and code blocks with formatting options.",
                                "positive": {"test_case_id": "TC_MD_EDIT_001_P", "scenario": "Writer creates an article with headings, images, and code blocks", "expected_result": "Article saved with all formatting intact; preview matches published view"},
                                "negative": {"test_case_id": "TC_MD_EDIT_001_N", "scenario": "Writer tries to embed a URL from an unsupported service", "expected_result": "Error: Embedded content from this source is not supported"},
                                "edge": {"test_case_id": "TC_MD_EDIT_001_E", "scenario": "Writer pastes a 20,000-word article from a document", "expected_result": "Content pasted with formatting preserved; editor handles large content with slight initial load time"}
                            },
                        ]
                    },
                    {
                        "story": "Publishing & Scheduling",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Medium writer with a completed draft, When they click 'Publish' and add tags, Then the article is published and discoverable in the selected topic feeds.",
                                "positive": {"test_case_id": "TC_MD_PUB_001_P", "scenario": "Writer publishes an article with 5 tags", "expected_result": "Article published; appears in topic feeds for all 5 tags"},
                                "negative": {"test_case_id": "TC_MD_PUB_001_N", "scenario": "Writer tries to publish with more than 5 tags", "expected_result": "Error: Maximum of 5 tags allowed per article"},
                                "edge": {"test_case_id": "TC_MD_PUB_001_E", "scenario": "Writer publishes an article behind the Medium paywall with Partner Program", "expected_result": "Article marked as 'Member-only'; non-subscribers see preview with subscription prompt"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Medium Partner Program & Earnings",
                "stories": [
                    {
                        "story": "Earnings from Member Reading Time",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Medium writer enrolled in the Partner Program, When members read their paywalled articles, Then earnings are calculated based on member reading time and displayed in the Stats dashboard.",
                                "positive": {"test_case_id": "TC_MD_EARN_001_P", "scenario": "Writer's article gets 10,000 member minutes of reading time", "expected_result": "Earnings calculated and displayed in Stats; payout scheduled for next month"},
                                "negative": {"test_case_id": "TC_MD_EARN_001_N", "scenario": "Writer not enrolled in Partner Program checks earnings", "expected_result": "Message: Enroll in the Partner Program to start earning from your stories"},
                                "edge": {"test_case_id": "TC_MD_EARN_001_E", "scenario": "Writer's article goes viral with 1 million reads in one day", "expected_result": "Earnings spike reflected in dashboard; stats may show slight delay during high-traffic periods"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 18. TINDER
# ============================================================
WEBSITES["Tinder"] = [
    {
        "epic": "Tinder Profile & Matching",
        "features": [
            {
                "feature": "Profile Setup & Management",
                "stories": [
                    {
                        "story": "Profile Photo Upload",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Tinder user, When they upload profile photos, Then the photos are displayed on their profile card for potential matches to view.",
                                "positive": {"test_case_id": "TC_TN_PHOTO_001_P", "scenario": "User uploads 6 photos from their gallery", "expected_result": "All 6 photos saved and displayed on profile card in uploaded order"},
                                "negative": {"test_case_id": "TC_TN_PHOTO_001_N", "scenario": "User tries to upload a photo that doesn't contain a face", "expected_result": "Warning: Profile photos should clearly show your face for best results"},
                                "edge": {"test_case_id": "TC_TN_PHOTO_001_E", "scenario": "User tries to upload a 10th photo when the maximum is 9", "expected_result": "Error: Maximum of 9 photos allowed. Remove a photo to add a new one"}
                            },
                        ]
                    },
                    {
                        "story": "Bio & Interests Setup",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Tinder user, When they write a bio and select interests from predefined categories, Then the bio and interests are displayed on their profile.",
                                "positive": {"test_case_id": "TC_TN_BIO_001_P", "scenario": "User writes a 200-character bio and selects 5 interests", "expected_result": "Bio and interests displayed on profile; interests shown as tags"},
                                "negative": {"test_case_id": "TC_TN_BIO_001_N", "scenario": "User tries to write a bio exceeding 500 characters", "expected_result": "Error: Bio cannot exceed 500 characters"},
                                "edge": {"test_case_id": "TC_TN_BIO_001_E", "scenario": "User writes a bio using only emojis", "expected_result": "Emoji-only bio saved and displayed correctly on profile"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Swiping & Match Discovery",
                "stories": [
                    {
                        "story": "Swiping on Profiles",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Tinder user browsing profiles, When they swipe right (like) on a profile and the other person has also swiped right, Then a match is created and both users are notified.",
                                "positive": {"test_case_id": "TC_TN_MATCH_001_P", "scenario": "User A swipes right on User B who has already swiped right on User A", "expected_result": "Match created; both users see 'It's a Match!' notification"},
                                "negative": {"test_case_id": "TC_TN_MATCH_001_N", "scenario": "User A swipes right but User B swipes left", "expected_result": "No match created; neither user is notified"},
                                "edge": {"test_case_id": "TC_TN_MATCH_001_E", "scenario": "Free user exhausts their daily swipe limit", "expected_result": "Message: You've used all your likes for today. Upgrade to Tinder Plus for unlimited likes"}
                            },
                        ]
                    },
                    {
                        "story": "Super Like Feature",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Tinder user, When they Super Like someone by swiping up, Then the recipient sees a special notification and the Super Like is shown on the user's profile card.",
                                "positive": {"test_case_id": "TC_TN_SLIKE_001_P", "scenario": "User swipes up to Super Like a profile", "expected_result": "Super Like sent; recipient sees blue star indicator on the user's profile card"},
                                "negative": {"test_case_id": "TC_TN_SLIKE_001_N", "scenario": "Free user uses their only daily Super Like and tries to send another", "expected_result": "Error: No Super Likes remaining. Upgrade for more Super Likes"},
                                "edge": {"test_case_id": "TC_TN_SLIKE_001_E", "scenario": "User accidentally swipes up and super likes someone", "expected_result": "Undo option available within 3 seconds to reverse the Super Like"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Tinder Messaging & Communication",
        "features": [
            {
                "feature": "Chat with Matches",
                "stories": [
                    {
                        "story": "Sending Messages to Matches",
                        "acceptance_criteria": [
                            {
                                "ac": "Given two Tinder users who have matched, When one sends a text message, Then the other receives it in their chat inbox with real-time delivery.",
                                "positive": {"test_case_id": "TC_TN_MSG_001_P", "scenario": "User sends 'Hello!' to their match", "expected_result": "Message delivered in real-time; appears in match's chat inbox"},
                                "negative": {"test_case_id": "TC_TN_MSG_001_N", "scenario": "User tries to send a message to someone they haven't matched with", "expected_result": "Error: You can only message people you've matched with"},
                                "edge": {"test_case_id": "TC_TN_MSG_001_E", "scenario": "User sends a message to a match who has since unmatched them", "expected_result": "Error: This match no longer exists. If someone unmatches, the conversation is deleted"}
                            },
                        ]
                    },
                    {
                        "story": "GIF & Media Sharing in Chat",
                        "acceptance_criteria": [
                            {
                                "ac": "Given two matched Tinder users in a chat, When one sends a GIF using the built-in GIF search, Then the GIF is displayed inline in the chat conversation.",
                                "positive": {"test_case_id": "TC_TN_GIF_001_P", "scenario": "User searches for 'happy' GIF and sends it in chat", "expected_result": "GIF displayed inline in the conversation for both users"},
                                "negative": {"test_case_id": "TC_TN_GIF_001_N", "scenario": "User searches for a GIF but no results match", "expected_result": "Message: No GIFs found for your search. Try different keywords"},
                                "edge": {"test_case_id": "TC_TN_GIF_001_E", "scenario": "User sends a GIF while on a very slow connection", "expected_result": "GIF queued; placeholder shown until upload completes; notification on successful send"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 19. DOORDASH
# ============================================================
WEBSITES["DoorDash"] = [
    {
        "epic": "DoorDash Food Ordering & Delivery",
        "features": [
            {
                "feature": "Restaurant Discovery",
                "stories": [
                    {
                        "story": "Browsing Nearby Restaurants",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a DoorDash user, When they enter a delivery address, Then nearby restaurants are displayed with delivery time, delivery fee, and ratings.",
                                "positive": {"test_case_id": "TC_DD_DISC_001_P", "scenario": "User enters a valid delivery address in a serviced area", "expected_result": "Nearby restaurants listed with estimated delivery times, fees, and star ratings"},
                                "negative": {"test_case_id": "TC_DD_DISC_001_N", "scenario": "User enters an address outside DoorDash's delivery zone", "expected_result": "Message: DoorDash is not yet available at this address"},
                                "edge": {"test_case_id": "TC_DD_DISC_001_E", "scenario": "User checks restaurants at 3 AM in an area with limited late-night options", "expected_result": "Only open restaurants shown; message about limited availability during late hours"}
                            },
                            {
                                "ac": "Given a DoorDash user, When they apply the 'Offers' filter, Then only restaurants with active promotions and discounts are shown.",
                                "positive": {"test_case_id": "TC_DD_OFFER_001_P", "scenario": "User applies 'Offers' filter during a promotional event", "expected_result": "Restaurants with active deals displayed; discount badge shown on each listing"},
                                "negative": {"test_case_id": "TC_DD_OFFER_001_N", "scenario": "User applies 'Offers' filter when no restaurants have active promotions", "expected_result": "Message: No offers available right now. Check back later"},
                                "edge": {"test_case_id": "TC_DD_OFFER_001_E", "scenario": "Promotion expires while user is browsing the filtered results", "expected_result": "Restaurant remains in list but deal badge removed on next refresh; notification about expired offer at checkout"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Order Tracking & Delivery",
                "stories": [
                    {
                        "story": "Live Delivery Map Tracking",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a DoorDash user with an active order, When the Dasher picks up the food, Then the user can track the Dasher's location on a live map with updated ETA.",
                                "positive": {"test_case_id": "TC_DD_TRACK_001_P", "scenario": "Dasher picks up the order and drives toward delivery address", "expected_result": "Live map shows Dasher location and real-time ETA updates"},
                                "negative": {"test_case_id": "TC_DD_TRACK_001_N", "scenario": "Dasher's phone loses GPS signal", "expected_result": "Message: Temporarily unable to update Dasher location. ETA may be approximate"},
                                "edge": {"test_case_id": "TC_DD_TRACK_001_E", "scenario": "Dasher gets a flat tire and order is significantly delayed", "expected_result": "Extended delay notification sent; option to cancel for full refund or wait with updated ETA"}
                            },
                        ]
                    },
                    {
                        "story": "Delivery Instructions",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a DoorDash user placing an order, When they add delivery instructions for the Dasher, Then the instructions are visible to the Dasher during delivery.",
                                "positive": {"test_case_id": "TC_DD_INST_001_P", "scenario": "User adds 'Leave at door, ring doorbell' as delivery instructions", "expected_result": "Instructions displayed to Dasher on their delivery screen"},
                                "negative": {"test_case_id": "TC_DD_INST_001_N", "scenario": "User enters delivery instructions exceeding the character limit", "expected_result": "Error: Delivery instructions cannot exceed 300 characters"},
                                "edge": {"test_case_id": "TC_DD_INST_001_E", "scenario": "User selects 'Hand it to me' but is not available at the door", "expected_result": "Dasher waits for 5-minute timer; then follows contactless delivery protocol and takes a photo"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "DoorDash DashPass Subscription",
        "features": [
            {
                "feature": "DashPass Benefits",
                "stories": [
                    {
                        "story": "Free Delivery on Eligible Orders",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a DashPass subscriber, When they order from an eligible restaurant with an order above the minimum subtotal, Then the delivery fee is waived.",
                                "positive": {"test_case_id": "TC_DD_PASS_001_P", "scenario": "DashPass member orders $18 from a DashPass-eligible restaurant (min $12)", "expected_result": "Delivery fee waived; savings shown at checkout"},
                                "negative": {"test_case_id": "TC_DD_PASS_001_N", "scenario": "DashPass member orders below the minimum subtotal", "expected_result": "Standard delivery fee applied; message about minimum subtotal for free delivery"},
                                "edge": {"test_case_id": "TC_DD_PASS_001_E", "scenario": "DashPass member's subtotal is exactly at the minimum threshold", "expected_result": "Delivery fee waived at exactly the minimum threshold amount"}
                            },
                        ]
                    },
                    {
                        "story": "DashPass Subscription Management",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a DashPass subscriber, When they cancel their subscription, Then DashPass benefits continue until the end of the current billing period.",
                                "positive": {"test_case_id": "TC_DD_PASS_002_P", "scenario": "User cancels DashPass mid-billing cycle", "expected_result": "Benefits retained until billing period ends; no further charges"},
                                "negative": {"test_case_id": "TC_DD_PASS_002_N", "scenario": "User tries to cancel a DashPass that is part of a free trial", "expected_result": "Cancellation processed; free trial access continues until trial end date"},
                                "edge": {"test_case_id": "TC_DD_PASS_002_E", "scenario": "User cancels and re-subscribes on the same day", "expected_result": "New billing cycle starts from re-subscription date; no gap in benefits"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# ============================================================
# 20. TWITCH
# ============================================================
WEBSITES["Twitch"] = [
    {
        "epic": "Twitch Live Streaming & Viewing",
        "features": [
            {
                "feature": "Stream Discovery & Browsing",
                "stories": [
                    {
                        "story": "Browsing Live Streams",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Twitch user, When they browse the directory, Then live streams are displayed organized by categories/games with viewer counts.",
                                "positive": {"test_case_id": "TC_TW_BROWSE_001_P", "scenario": "User browses the 'Just Chatting' category", "expected_result": "Live streams in Just Chatting displayed sorted by viewer count with thumbnails"},
                                "negative": {"test_case_id": "TC_TW_BROWSE_001_N", "scenario": "User browses a category with no live streams", "expected_result": "Message: No one is live in this category right now. Check back later"},
                                "edge": {"test_case_id": "TC_TW_BROWSE_001_E", "scenario": "User browses during a major event when 10,000+ streams are live in one category", "expected_result": "Streams loaded in batches with infinite scroll; sorted by viewer count by default"}
                            },
                        ]
                    },
                    {
                        "story": "Following Channels",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Twitch user, When they follow a channel, Then they receive notifications when the streamer goes live.",
                                "positive": {"test_case_id": "TC_TW_FOLLOW_001_P", "scenario": "User follows a streamer who goes live the next day", "expected_result": "Push/email notification sent: 'StreamerName is now live!'"},
                                "negative": {"test_case_id": "TC_TW_FOLLOW_001_N", "scenario": "User follows a streamer but has all notifications disabled", "expected_result": "No notification sent; stream appears in 'Followed Channels' sidebar when live"},
                                "edge": {"test_case_id": "TC_TW_FOLLOW_001_E", "scenario": "User follows 2000 channels (maximum limit)", "expected_result": "All channels followed; attempting to follow one more shows 'Maximum followed channels reached'"}
                            },
                        ]
                    },
                ]
            },
            {
                "feature": "Chat & Interaction",
                "stories": [
                    {
                        "story": "Live Chat Messaging",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Twitch viewer watching a live stream, When they type a message in chat, Then the message appears in the stream's chat in real-time.",
                                "positive": {"test_case_id": "TC_TW_CHAT_001_P", "scenario": "Viewer sends a chat message during a live stream", "expected_result": "Message appears in chat feed visible to all viewers and the streamer"},
                                "negative": {"test_case_id": "TC_TW_CHAT_001_N", "scenario": "Viewer tries to chat in a subscriber-only channel without being a subscriber", "expected_result": "Error: This chat is in subscribers-only mode. Subscribe to chat"},
                                "edge": {"test_case_id": "TC_TW_CHAT_001_E", "scenario": "Viewer sends a message during a high-traffic stream with 100k viewers and slow mode enabled", "expected_result": "Message sent after slow mode cooldown; message displayed in chat despite high volume"}
                            },
                        ]
                    },
                    {
                        "story": "Channel Point Redemptions",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Twitch viewer with accumulated channel points, When they redeem points for a custom reward, Then the reward is triggered and the streamer is notified.",
                                "positive": {"test_case_id": "TC_TW_PTS_001_P", "scenario": "Viewer redeems 5000 points for 'Highlight My Message' reward", "expected_result": "Message highlighted in chat; points deducted from viewer's balance"},
                                "negative": {"test_case_id": "TC_TW_PTS_001_N", "scenario": "Viewer tries to redeem a reward they don't have enough points for", "expected_result": "Error: Insufficient channel points. You need 2000 more points for this reward"},
                                "edge": {"test_case_id": "TC_TW_PTS_001_E", "scenario": "Viewer redeems points at the exact moment the streamer pauses redemptions", "expected_result": "Redemption processed if submitted before pause; points refunded if caught in transition window"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
    {
        "epic": "Twitch Monetization & Subscriptions",
        "features": [
            {
                "feature": "Channel Subscriptions",
                "stories": [
                    {
                        "story": "Subscribing to a Channel",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Twitch user, When they subscribe to a channel at Tier 1, 2, or 3, Then they gain subscriber benefits including ad-free viewing, custom emotes, and a subscriber badge.",
                                "positive": {"test_case_id": "TC_TW_SUB_001_P", "scenario": "User subscribes at Tier 1 ($4.99/month)", "expected_result": "Subscription active; ad-free viewing, custom emotes, and subscriber badge unlocked"},
                                "negative": {"test_case_id": "TC_TW_SUB_001_N", "scenario": "User's payment method fails during subscription", "expected_result": "Error: Payment failed. Please update your payment method to subscribe"},
                                "edge": {"test_case_id": "TC_TW_SUB_001_E", "scenario": "User uses their free Prime Gaming sub on a channel they're already subscribed to", "expected_result": "Free sub stacks as a renewal; existing sub extended by one month without double-charging"}
                            },
                        ]
                    },
                    {
                        "story": "Gift Subscriptions",
                        "acceptance_criteria": [
                            {
                                "ac": "Given a Twitch user, When they gift subscriptions to random viewers in a channel, Then the selected number of random non-subscribed viewers receive gift subs and the gifter is recognized in chat.",
                                "positive": {"test_case_id": "TC_TW_GIFT_001_P", "scenario": "User gifts 5 subs to random viewers in a channel", "expected_result": "5 random non-subscribers receive Tier 1 sub; gifter announcement in chat"},
                                "negative": {"test_case_id": "TC_TW_GIFT_001_N", "scenario": "User tries to gift 10 subs but only 3 non-subscribers are in chat", "expected_result": "Only 3 gift subs distributed; remaining 7 subs held as unclaimed or refunded"},
                                "edge": {"test_case_id": "TC_TW_GIFT_001_E", "scenario": "User gifts 100 subs during a massive event with 50,000 viewers", "expected_result": "100 random non-subscribers selected from active viewers; gifter mega-recognized in chat with animation"}
                            },
                        ]
                    },
                ]
            },
        ]
    },
]

# Now generate all 500 rows
def make_entry(epic, feature, story, ac, positive, negative, edge):
    return {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": {
                "context": {
                    "epic": epic,
                    "feature": feature,
                    "story": story
                },
                "acceptance_criteria": ac
            }},
            {"role": "assistant", "content": {
                "test_cases": {
                    "positive": positive,
                    "negative": negative,
                    "edge": edge
                }
            }}
        ]
    }

def generate_all():
    rows = []
    for website_name, epics in WEBSITES.items():
        for epic_data in epics:
            epic = epic_data["epic"]
            for feature_data in epic_data["features"]:
                feature = feature_data["feature"]
                for story_data in feature_data["stories"]:
                    story = story_data["story"]
                    for ac_data in story_data["acceptance_criteria"]:
                        entry = make_entry(
                            epic, feature, story,
                            ac_data["ac"],
                            ac_data["positive"],
                            ac_data["negative"],
                            ac_data["edge"]
                        )
                        rows.append(entry)
    return rows

if __name__ == "__main__":
    rows = generate_all()
    print(f"Generated {len(rows)} rows from hardcoded data.")
    
    # We need 500 rows total. If we have fewer, we need to see how many more.
    if len(rows) < 500:
        print(f"Need {500 - len(rows)} more rows. Will be added in next batch.")
    
    # Write what we have
    with open("Dataset_For_Fine-Tuning_v2.jsonl", "w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    
    print(f"Written {len(rows)} rows to Dataset_For_Fine-Tuning_v2.jsonl")
