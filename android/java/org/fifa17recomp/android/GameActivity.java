package org.fifa17recomp.android;
import org.libsdl.app.SDLActivity;
import android.os.Bundle;
import android.system.Os;
import android.util.Log;
import java.io.File;

public class GameActivity extends SDLActivity {
    @Override protected void onCreate(Bundle state) {
        try {
            Os.setenv("FIFA17_NATIVE_LIB_DIR", getApplicationInfo().nativeLibraryDir, true);
            Os.chdir(getFilesDir().getAbsolutePath());
        } catch (Exception e) { Log.e("FIFA17","Native setup failed",e); }
        super.onCreate(state);
    }
    @Override protected String[] getLibraries() {
        return new String[]{"c++_shared", "rexruntime", "main"};
    }
    @Override protected String[] getArguments() {
        File root = getExternalFilesDir(null);
        if (root == null) root = getFilesDir();
        File saves = new File(getFilesDir(),"saves");
        File cache = new File(getFilesDir(),"shadercache");
        saves.mkdirs(); cache.mkdirs();
        return new String[]{"--gpu_plugin=xenos","--game_data_root=" + new File(root,"game").getAbsolutePath(),
            "--user_data_root="+saves.getAbsolutePath(), "--cache_root="+cache.getAbsolutePath()};
    }
}
