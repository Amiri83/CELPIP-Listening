package ca.amir.listening;

import android.app.Activity;
import android.content.Intent;
import android.media.AudioManager;
import android.net.Uri;
import android.os.Bundle;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebSettings;
import android.webkit.WebView;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONObject;

/** Hosts the bundled page (assets/index.html). The network is used only to download packs from GitHub. */
public class Main extends Activity {
    private WebView web;
    private Packs packs;
    private final ExecutorService worker = Executors.newSingleThreadExecutor();

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        packs = new Packs(getNoBackupFilesDir());
        web = new WebView(this);
        web.setBackgroundColor(0xffdfe6ec);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        web.addJavascriptInterface(new Bridge(), "Native");
        setContentView(web);
        web.loadUrl("file:///android_asset/index.html");
    }

    /** Tells the page how a job is going: state is "at", "done" or "failed". */
    private void tell(final String job, final String state, final Object value) {
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                if (!isDestroyed()) web.evaluateJavascript("onNative(" + JSONObject.quote(job) + "," + JSONObject.quote(state)
                        + "," + JSONObject.quote(String.valueOf(value)) + ")", null);
            }
        });
    }

    private class Bridge {
        @JavascriptInterface
        public String media() { return Uri.fromFile(packs.media) + "/"; }

        /** Opens a GitHub page in the phone's browser. */
        @JavascriptInterface
        public void open(String url) {
            if (!url.startsWith("https://github.com/")) return;
            try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Exception e) { /* no browser */ }
        }

        @JavascriptInterface
        public String installed() { return packs.installed(); }

        @JavascriptInterface
        public String data() {
            try { return packs.savedData(); } catch (Exception e) { return ""; }
        }

        @JavascriptInterface
        public void refresh() {
            worker.execute(new Runnable() {
                @Override
                public void run() {
                    try { packs.fetchData(); tell("data", "done", ""); } catch (Exception e) { tell("data", "failed", e.getMessage()); }
                }
            });
        }

        @JavascriptInterface
        public void install(final String pack, final String sha) {
            worker.execute(new Runnable() {
                @Override
                public void run() {
                    try {
                        packs.install(pack, sha, new Packs.Progress() {
                            @Override
                            public void at(long done) { tell(pack, "at", done); }
                        });
                        tell(pack, "done", "");
                    } catch (Exception e) { tell(pack, "failed", e.getMessage()); }
                }
            });
        }

        @JavascriptInterface
        public void remove(String pack, String ids) { packs.remove(pack, ids); }
    }

    @Override
    protected void onPause() {
        web.evaluateJavascript("window.appPause&&appPause()", null);
        super.onPause();
    }

    @Override
    protected void onDestroy() {
        worker.shutdown();
        web.destroy();
        super.onDestroy();
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("window.appBack?appBack():false", new ValueCallback<String>() {
            @Override
            public void onReceiveValue(String handled) {
                if (!"true".equals(handled)) moveTaskToBack(true);
            }
        });
    }
}
