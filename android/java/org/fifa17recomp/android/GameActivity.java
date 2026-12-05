package org.fifa17recomp.android;
import org.libsdl.app.SDLActivity;
import java.io.File;

public class GameActivity extends SDLActivity {
    @Override protected String[] getLibraries() {
        return new String[]{"c++_shared", "rexruntime", "main"};
    }
    @Override protected String[] getArguments() {
        File root = getExternalFilesDir(null);
        if (root == null) root = getFilesDir();
        return new String[]{"--game_data_root=" + new File(root,"game").getAbsolutePath()};
    }
}
