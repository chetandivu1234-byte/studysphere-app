package org.studysphere;

import android.net.Uri;
import android.webkit.WebResourceRequest;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.util.Locale;

/**
 * Keeps StudySphere's in-app browser on the official education websites.
 *
 * A link to any other site does not open, and a plain http link to an allowed
 * site is loaded over https instead. The allowed hosts come from the app
 * (Assets/web_resources.json plus Indian government domains).
 */
public class SafeWebViewClient extends WebViewClient {

    private final String[] hosts;

    public SafeWebViewClient(String[] allowedHosts) {
        hosts = allowedHosts == null ? new String[0] : allowedHosts;
    }

    private boolean allowed(String host) {
        if (host == null) {
            return false;
        }
        host = host.toLowerCase(Locale.ROOT);
        for (String candidate : hosts) {
            if (host.equals(candidate) || host.endsWith("." + candidate)) {
                return true;
            }
        }
        return false;
    }

    @Override
    public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
        return shouldBlockOrUpgrade(view, request.getUrl());
    }

    @Override
    public boolean shouldOverrideUrlLoading(WebView view, String url) {
        return shouldBlockOrUpgrade(view, Uri.parse(url));
    }

    private boolean shouldBlockOrUpgrade(WebView view, Uri uri) {
        if (uri == null || uri.getUserInfo() != null
                || (uri.getPort() != -1 && uri.getPort() != 443)
                || !"https".equals(uri.getScheme()) && !"http".equals(uri.getScheme())
                || !allowed(uri.getHost())) {
            return true;                       // untrusted scheme or another website
        }
        String scheme = uri.getScheme();
        if ("https".equals(scheme)) {
            return false;                      // official site, secure: load it here
        }
        if ("http".equals(scheme)) {
            view.loadUrl(uri.buildUpon().scheme("https").build().toString());
        }
        return true;
    }
}
