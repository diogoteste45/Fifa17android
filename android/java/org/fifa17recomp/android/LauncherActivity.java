package org.fifa17recomp.android;
import android.app.Activity;
import android.os.Bundle;
import android.content.Intent;
import android.net.Uri;
import android.provider.DocumentsContract;
import android.database.Cursor;
import android.widget.*;
import java.io.*;

public class LauncherActivity extends Activity {
    private TextView status;
    private Button start, choose;
    private File root;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        root = getExternalFilesDir(null);
        if(root == null) root = getFilesDir();
        root = new File(root, "game");
        LinearLayout l = new LinearLayout(this); l.setOrientation(1); l.setPadding(32,32,32,32);
        status = new TextView(this); l.addView(status);
        choose = new Button(this); choose.setText("Importar pasta do jogo"); l.addView(choose);
        start = new Button(this); start.setText("Iniciar teste"); l.addView(start);
        choose.setOnClickListener(v -> startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT_TREE), 10));
        start.setOnClickListener(v -> startActivity(new Intent(this,GameActivity.class)));
        setContentView(l); refresh();
    }
    private void refresh() {
        boolean valid = new File(root,"default.xex").isFile();
        status.setText(valid ? "XEX encontrado. Build experimental." : "Selecione a pasta extraída contendo default.xex.");
        start.setEnabled(valid);
    }
    @Override protected void onActivityResult(int req,int res,Intent data) {
        super.onActivityResult(req,res,data);
        if(req!=10 || res!=RESULT_OK || data==null || data.getData()==null) return;
        Uri tree=data.getData(); choose.setEnabled(false); start.setEnabled(false);
        status.setText("Copiando arquivos para armazenamento do aplicativo...");
        new Thread(() -> {
            try {
                root.mkdirs(); copyTree(tree,DocumentsContract.getTreeDocumentId(tree),root);
                runOnUiThread(() -> {choose.setEnabled(true); refresh();});
            } catch(Exception e) {
                runOnUiThread(() -> {choose.setEnabled(true); start.setEnabled(false); status.setText("Falha: "+e.getMessage());});
            }
        }).start();
    }
    private void copyTree(Uri tree,String id,File dest) throws IOException {
        Uri children=DocumentsContract.buildChildDocumentsUriUsingTree(tree,id);
        String[] cols={DocumentsContract.Document.COLUMN_DOCUMENT_ID,DocumentsContract.Document.COLUMN_DISPLAY_NAME,DocumentsContract.Document.COLUMN_MIME_TYPE};
        try(Cursor c=getContentResolver().query(children,cols,null,null,null)) {
            if(c==null) throw new IOException("Pasta inacessível");
            while(c.moveToNext()) {
                String child=c.getString(0),name=c.getString(1),mime=c.getString(2);
                if(name==null||name.equals(".")||name.equals("..")||name.contains("/")||name.contains("\\")) throw new IOException("Nome inválido");
                if(name.equalsIgnoreCase("default.xex") && dest.equals(root)) name="default.xex";
                File out=new File(dest,name);
                if(DocumentsContract.Document.MIME_TYPE_DIR.equals(mime)) {
                    if(!out.isDirectory()&&!out.mkdirs()) throw new IOException("Falha criando pasta");
                    copyTree(tree,child,out);
                } else {
                    Uri doc=DocumentsContract.buildDocumentUriUsingTree(tree,child);
                    File tmp=new File(dest,name+".importing");
                    try(InputStream in=getContentResolver().openInputStream(doc); OutputStream os=new FileOutputStream(tmp)) {
                        if(in==null) throw new IOException("Arquivo inacessível");
                        byte[] buf=new byte[262144]; int n;
                        while((n=in.read(buf))!=-1) os.write(buf,0,n);
                    }
                    if(!tmp.renameTo(out)) throw new IOException("Falha movendo "+name);
                }
            }
        }
    }
}
