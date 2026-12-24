from django.apps import AppConfig


class GenomeConfig(AppConfig):
    """The Genome plugin: the reference genome drawn as a circle or a line, with the
    mutations of the samples a reader chooses marked on it.

    A page in the experiment section (**Genome**, at `/genome/`), a panel of the same name on
    the experiment's Overview, and an About section. Nothing is stored: the page is handed
    every sample and every present call of the experiment as JSON, and decides in the
    browser which of them to draw and how: one sample on one ring, one population as one
    ring per time point, innermost earliest, or any number of samples as stacked tracks
    along a linear axis, ordered by treatment, population and time point.

    The design -- one ring, each mutation a mark coloured by its type, a deletion or
    amplification long enough to see drawn over its extent -- is that of
    https://github.com/PadmanabhanKann/genome_visualisation, which renders breseq output
    with NG-Circos. Nothing is copied from it: NG-Circos is licensed for non-commercial use
    only, which an MIT component cannot carry, so the drawing here is the plugin's own SVG.
    """

    name = 'mutint_genome'

    def ready(self):
        from django.urls import include, re_path
        from mutint_common.about_registry import register_about_section
        from mutint_common.nav_registry import EXPERIMENT_SECTION, register_nav_item
        from mutint_common.panel_registry import register_overview_panel
        from mutint_common.plugin_registry import register_plugin_urlpatterns
        from mutint_genome.panel import genome_panel_context
        from mutint_genome.version import __version__

        from django.views.generic import RedirectView

        register_plugin_urlpatterns([
            re_path(r'^genome/', include('mutint_genome.urls')),
            # The page was /circos/ until the plugin was renamed; old links land here.
            re_path(r'^circos/$', RedirectView.as_view(pattern_name='genome', query_string=True)),
        ])
        register_nav_item('Genome', url_name='genome', section=EXPERIMENT_SECTION)

        register_overview_panel(self, name='genome', title='Genome',
                                template='genome/panel.html',
                                context=genome_panel_context)

        register_about_section(self, name='mutint-genome', version=__version__,
                               template='about/sections/mutint_genome.html')
