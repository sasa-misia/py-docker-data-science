# Python data science image: a locked set of libraries, a Jupyter/Spyder kernel and a zsh terminal
FROM ghcr.io/astral-sh/uv:0.14 AS uv

FROM python:3.13-slim-trixie

# set of libraries in pyproject.toml: small, normal or large (each one contains the previous)
ARG VARIANT=normal

ARG USERNAME=pyuser
ARG USER_UID=1000
ARG USER_GID=$USER_UID
ARG ZSH_AUTOSUGGESTIONS_VERSION=v0.7.1
ARG ZSH_SYNTAX_HIGHLIGHTING_VERSION=0.8.0

# libgomp1 is needed by LightGBM and XGBoost, build-essential by libraries you may add
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    ca-certificates \
    command-not-found \
    curl \
    git \
    jq \
    less \
    libgomp1 \
    locales \
    nano \
    openssh-client \
    sudo \
    zsh \
    && rm -rf /var/lib/apt/lists/*

RUN sed -i 's/^# *\(en_US.UTF-8\)/\1/' /etc/locale.gen && locale-gen
ENV LANG=en_US.UTF-8

COPY --from=uv /uv /uvx /usr/local/bin/

# non-root user with sudo; visudo fails the build if the rule is not valid
RUN groupadd --gid "$USER_GID" "$USERNAME" && \
    useradd --uid "$USER_UID" --gid "$USER_GID" -ms /bin/zsh "$USERNAME" && \
    echo "$USERNAME ALL=(root) NOPASSWD:ALL" > "/etc/sudoers.d/$USERNAME" && \
    chmod 0440 "/etc/sudoers.d/$USERNAME" && \
    visudo -c && \
    install -d -o "$USERNAME" -g "$USERNAME" /workspace /commandhistory /opt/venv

COPY --chmod=755 docker/start-kernel.sh /usr/local/bin/start-kernel

USER $USERNAME

# Oh My Zsh with suggestions and syntax highlighting
RUN git clone --depth 1 https://github.com/ohmyzsh/ohmyzsh.git ~/.oh-my-zsh && \
    git clone --depth 1 --branch "$ZSH_AUTOSUGGESTIONS_VERSION" \
        https://github.com/zsh-users/zsh-autosuggestions ~/.oh-my-zsh/custom/plugins/zsh-autosuggestions && \
    git clone --depth 1 --branch "$ZSH_SYNTAX_HIGHLIGHTING_VERSION" \
        https://github.com/zsh-users/zsh-syntax-highlighting ~/.oh-my-zsh/custom/plugins/zsh-syntax-highlighting

# the libraries live outside /workspace, so mounting the project does not hide them
# (compiled once here, or every new container would do it again)
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never \
    UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1
COPY --chown=$USERNAME:$USERNAME pyproject.toml uv.lock /workspace/
WORKDIR /workspace
RUN uv sync --locked --no-cache --no-default-groups --group "$VARIANT"

COPY --chown=$USERNAME:$USERNAME docker/zshrc /home/$USERNAME/.zshrc

ENV SHELL=/bin/zsh PATH="/opt/venv/bin:/home/$USERNAME/.local/bin:$PATH" VIRTUAL_ENV=/opt/venv VARIANT=$VARIANT

# kernel (8888-8892) and JupyterLab (8900)
EXPOSE 8888-8892 8900
CMD ["/bin/zsh"]
