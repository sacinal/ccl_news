package io.github.sacinal.ccl;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Bitmap;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/** 一个外壳：全屏打开线上的「刷文献」页面。网页更新后 App 自动是新版，不用重装。 */
public class MainActivity extends Activity {
    private static final String HOME = "https://sacinal.github.io/ccl_news/swipe.html";
    private static final String HOST = "sacinal.github.io";
    private WebView web;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        web.setBackgroundColor(0xFFEFECE6);
        setContentView(web);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);          // 收藏、打卡、经验值存在 localStorage
        s.setDatabaseEnabled(true);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setTextZoom(100);
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req) {
                Uri u = req.getUrl();
                if (HOST.equals(u.getHost())) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception ignored) {}
                return true;                        // 论文原文等外部链接用手机浏览器打开
            }
            @Override
            public void onReceivedError(WebView v, WebResourceRequest req, WebResourceError err) {
                if (req.isForMainFrame()) {
                    v.loadDataWithBaseURL(null,
                        "<html><body style='font-family:sans-serif;background:#efece6;color:#1d2327;text-align:center;padding:30vh 24px'>"
                        + "<h2>没有连上网络</h2><p>刷文献需要联网获取每日文献。</p>"
                        + "<p><a href='" + HOME + "' style='color:#8a3b2e;font-size:18px'>点这里重试</a></p></body></html>",
                        "text/html", "utf-8", null);
                }
            }
        });
        if (state != null) web.restoreState(state); else web.loadUrl(HOME);
    }

    @Override protected void onSaveInstanceState(Bundle out) { super.onSaveInstanceState(out); web.saveState(out); }

    @Override
    public void onBackPressed() {
        if (web.canGoBack()) web.goBack(); else super.onBackPressed();
    }
}
