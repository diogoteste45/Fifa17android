#include "generated/default_final/fifa17_init.h"
#include <rex/rex_app.h>
class Fifa17App final : public rex::ReXApp {
 public:
  using rex::ReXApp::ReXApp;
  static std::unique_ptr<rex::ui::WindowedApp> Create(rex::ui::WindowedAppContext& ctx) {
    return std::unique_ptr<Fifa17App>(new Fifa17App(ctx, "fifa17", PPCImageConfig));
  }
};
REX_DEFINE_APP(fifa17, Fifa17App::Create)
