package io.serein.app;

import android.app.Activity;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.TextView;
import com.google.android.gms.ads.*;
import com.google.android.ump.*;

/** Native banner only. The bundled WebView never loads advertising code. */
final class AdsController {
    private final Activity activity;
    private final LinearLayout container;
    private final ConsentInformation consent;
    private AdView banner;
    private boolean initialized, initializing, sessionActive, destroyed;
    private volatile boolean privacyRequired;

    AdsController(Activity activity, LinearLayout container) {
        this.activity = activity;
        this.container = container;
        consent = UserMessagingPlatform.getConsentInformation(activity);
        container.setVisibility(View.GONE);
    }

    void start() {
        if (!BuildConfig.ADS_ENABLED) return;
        // Official demo app/unit only, never a production ID in debug builds.
        if (BuildConfig.DEBUG) { initialize(); return; }
        consent.requestConsentInfoUpdate(activity, new ConsentRequestParameters.Builder().build(),
            () -> UserMessagingPlatform.loadAndShowConsentFormIfRequired(activity, error -> maybeInitialize()),
            error -> maybeInitialize());
        maybeInitialize();
    }

    private boolean allowed() { return BuildConfig.DEBUG || consent.canRequestAds(); }

    private void maybeInitialize() {
        privacyRequired = consent.getPrivacyOptionsRequirementStatus() == ConsentInformation.PrivacyOptionsRequirementStatus.REQUIRED;
        if (allowed()) initialize();
        else { clearBanner(); container.setVisibility(View.GONE); }
    }

    private void initialize() {
        if (destroyed || initializing || initialized || !allowed()) return;
        initializing = true;
        MobileAds.setAppMuted(true);
        MobileAds.setRequestConfiguration(new RequestConfiguration.Builder()
            .setMaxAdContentRating(RequestConfiguration.MAX_AD_CONTENT_RATING_G).build());
        new Thread(() -> MobileAds.initialize(activity, status -> activity.runOnUiThread(() -> {
            initializing = false;
            if (destroyed) return;
            initialized = true;
            showBanner();
        })), "serein-admob-init").start();
    }

    private void showBanner() {
        if (!initialized || destroyed || sessionActive || !allowed() || banner != null) return;
        TextView label = new TextView(activity);
        label.setText(BuildConfig.DEBUG ? R.string.test_advertisement : R.string.advertisement);
        label.setTextSize(12);
        label.setGravity(android.view.Gravity.CENTER);
        container.addView(label);
        banner = new AdView(activity);
        banner.setAdUnitId(BuildConfig.AD_UNIT_ID);
        int width = Math.max(320, (int)(activity.getResources().getDisplayMetrics().widthPixels /
            activity.getResources().getDisplayMetrics().density));
        banner.setAdSize(AdSize.getCurrentOrientationAnchoredAdaptiveBannerAdSize(activity, width));
        container.addView(banner);
        banner.setAdListener(new AdListener() {
            @Override public void onAdLoaded() { if (!sessionActive && !destroyed) container.setVisibility(View.VISIBLE); }
            @Override public void onAdFailedToLoad(LoadAdError error) { container.setVisibility(View.GONE); }
        });
        banner.loadAd(new AdRequest.Builder().build());
    }

    void sessionActive(boolean active) {
        sessionActive = active;
        // Destroy prevents automatic ad refreshes throughout a meditation.
        if (active) { clearBanner(); container.setVisibility(View.GONE); }
        else showBanner();
    }

    void privacyOptions() {
        if (!BuildConfig.ADS_ENABLED || BuildConfig.DEBUG) return;
        if (consent.getPrivacyOptionsRequirementStatus() == ConsentInformation.PrivacyOptionsRequirementStatus.REQUIRED) {
            clearBanner();
            container.setVisibility(View.GONE);
            UserMessagingPlatform.showPrivacyOptionsForm(activity, error -> {
                if (allowed()) { if (initialized) showBanner(); else initialize(); }
            });
        }
    }
    boolean hasPrivacyOptions() { return privacyRequired; }

    private void clearBanner() {
        if (banner != null) { banner.destroy(); banner = null; }
        container.removeAllViews();
    }
    void pause() { if (banner != null) banner.pause(); }
    void resume() { if (banner != null) banner.resume(); }
    void destroy() { destroyed = true; clearBanner(); }
}
