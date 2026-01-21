from django.forms.widgets import ClearableFileInput, CheckboxInput
from django.utils.safestring import mark_safe


class PreviewFileInput(ClearableFileInput):
    def render(self, name, value, attrs=None, renderer=None):

        input_html = super().render(name, value, attrs, renderer)

        wrapper_start = f'<div class="main-picture-wrapper" data-field="{name}" style="display:inline-block;">'
        wrapper_end = '</div>'

        if value and hasattr(value, "url"):
            html = f"""
            {wrapper_start}
                <div class="position-relative" style="width:120px;height:80px;">
                    <img src="{value.url}" class="main-picture-preview"
                         style="width:120px;height:80px;object-fit:cover;border-radius:8px;border:1px solid #ccc;" />

                    <button type="button" onclick="deleteMainPicture()"
                            class="btn btn-danger btn-sm position-absolute"
                            style="top:-8px;right:-8px;border-radius:50%;padding:1px 8px;">
                        ×
                    </button>
                </div>

                <div style="display:none">{input_html}</div>
            {wrapper_end}
            """
            return mark_safe(html)

        html = f"""
        {wrapper_start}
            <div class="position-relative" style="width:120px;height:80px;cursor:pointer;"
                 onclick="document.getElementById('{attrs['id']}').click()">
                <svg width="120" height="80">
                    <rect width="120" height="80"
                        rx="10" ry="10"
                        fill="orange" fill-opacity="0.1"
                        stroke="orange" stroke-width="4" stroke-dasharray="10,5"/>
                    <text x="60" y="50" text-anchor="middle" fill="orange"
                          font-size="30" font-weight="bold">+</text>
                </svg>

                <img src="#" class="main-picture-preview"
                     style="display:none;width:120px;height:80px;object-fit:cover;border-radius:8px;border:1px solid #ccc;">
            </div>

            <div style="display:none">{input_html}</div>
        {wrapper_end}
        """
        return mark_safe(html)

class PreviewSecondaryFileInput(ClearableFileInput):
    def render(self, name, value, attrs=None, renderer=None):

        input_html = super().render(name, value, attrs, renderer)

        wrapper_start = f'<div class="secondary-picture-wrapper" data-field="{name}" style="display:inline-block;">'
        wrapper_end = '</div>'

        if value and hasattr(value, "url"):
            html = f"""
            {wrapper_start}
                <div class="position-relative" style="width:120px;height:80px;">
                    <img src="{value.url}" class="secondary-picture-preview"
                         style="width:120px;height:80px;object-fit:cover;border-radius:8px;border:1px solid #ccc;" />

                    <button type="button" onclick="deleteMainPicture()"
                            class="btn btn-danger btn-sm secondary-picture-delete-btn position-absolute"
                            style="top:-8px;right:-8px;border-radius:50%;padding:1px 8px;">
                        ×
                    </button>
                </div>

                <div style="display:none">{input_html}</div>
            {wrapper_end}
            """
            return mark_safe(html)

        html = f"""
        {wrapper_start}
            <div class="position-relative" style="width:120px;height:80px;cursor:pointer;"
                 onclick="document.getElementById('{attrs['id']}').click()">

                <svg width="120" height="80">
                    <rect width="120" height="80"
                        rx="10" ry="10"
                        fill="orange" fill-opacity="0.1"
                        stroke="orange" stroke-width="4" stroke-dasharray="10,5"/>
                    <text x="60" y="50" text-anchor="middle" fill="orange"
                          font-size="30" font-weight="bold">+</text>
                </svg>

                <img src="#" class="secondary-picture-preview"
                     style="display:none;width:120px;height:80px;object-fit:cover;border-radius:8px;border:1px solid #ccc;">
            </div>

            <div style="display:none">{input_html}</div>
        {wrapper_end}
        """
        return mark_safe(html)


class PreviewBannerInput(ClearableFileInput):
    def render(self, name, value, attrs=None, renderer=None):

        input_html = super().render(name, value, attrs, renderer)

        wrapper_start = f'<div class="preview-image" data-field="{name}" style="display:inline-block;">'
        wrapper_end = '</div>'

        if value and hasattr(value, "url"):
            html = f"""
            {wrapper_start}
                <div class="position-relative" style="width:120px;height:80px;">
                    <img src="{value.url}" class="preview-image"
                         style="width:120px;height:80px;object-fit:cover;border-radius:8px;border:1px solid #ccc;" />

                    <button type="button"
                            class="btn btn-danger btn-sm position-absolute delete-content-button"
                            style="top:-8px;right:-8px;border-radius:50%;padding:1px 8px;">
                        ×
                    </button>
                </div>

                <div style="display:none">{input_html}</div>
            {wrapper_end}
            """
            return mark_safe(html)

        html = f"""
        {wrapper_start}
            <div class="position-relative" style="width:120px;height:80px;cursor:pointer;">

                <svg width="120" height="80">
                    <rect width="120" height="80"
                        rx="10" ry="10"
                        fill="orange" fill-opacity="0.1"
                        stroke="orange" stroke-width="4" stroke-dasharray="10,5"/>
                    <text x="60" y="50" text-anchor="middle" fill="orange"
                          font-size="30" font-weight="bold">+</text>
                </svg>

                <img src="#" class="preview-image"
                     style="display:none;width:120px;height:80px;object-fit:cover;border-radius:8px;border:1px solid #ccc;">
            </div>

            <div style="display:none">{input_html}</div>
        {wrapper_end}
        """
        return mark_safe(html)


class Toggle(CheckboxInput):
    def render(self, name, value, attrs=None, renderer=None):
        # Get the default attributes
        if attrs is None:
            attrs = {}

        # Build the checkbox attributes
        final_attrs = self.build_attrs(attrs, {'type': 'checkbox', 'name': name})

        # Add checked attribute if value is True
        if value:
            final_attrs['checked'] = 'checked'

        # Remove class 'form-control' if present (it breaks checkbox styling)
        if 'class' in final_attrs:
            final_attrs['class'] = final_attrs['class'].replace('form-control', '').strip()

        # Build attribute string
        attr_string = ' '.join([f'{k}="{v}"' if v is not True else k for k, v in final_attrs.items()])

        html = f'''
            <label class="switch">
                <input {attr_string}>
                <span class="slider round"></span>
            </label>
        '''

        return mark_safe(html)
